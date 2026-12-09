from django.conf import settings
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage, ToolMessage
from langchain_groq import ChatGroq

from starlink_assistant.core.logging import get_logger
from starlink_assistant.core.sql_permissions import current_assistant_user
from starlink_assistant.core.vanna_client import (
    PermissionDeniedSQLError,
    get_refusal_message,
)
from starlink_assistant.domains.client_full_profil import get_client_full_profile
from starlink_assistant.domains.clients.tools import ask_clients_database
from starlink_assistant.domains.facture.tools import ask_facture_database
from starlink_assistant.domains.installations.tools import ask_installations_database
from starlink_assistant.domains.kits_abonnements.tools import ask_kits_abonnements_database
from starlink_assistant.domains.support_tickets.tools import ask_support_tickets_database
from starlink_assistant.models import AssistantConversation, AssistantMessage
from starlink_assistant.orchestration.policies import validate_message

logger = get_logger(__name__)

_GREETINGS = {
    "bonjour", "bonsoir", "salut", "hello", "hey", "coucou",
    "bonjour!", "bonsoir!", "salut!", "hello!", "hey!", "coucou!",
    "bonjour.", "bonsoir.", "salut.", "hello.", "hey.", "coucou.",
    "bnj", "bsr", "slt",
}

_GREETING_REPLIES = [
    "Bonjour ! Comment puis-je vous aider aujourd'hui sur les données Starlink ?",
    "Bonjour ! Je suis votre assistant Starlink. Que souhaitez-vous consulter ?",
    "Hello ! Je peux vous renseigner sur les factures, clients, abonnements, installations ou tickets de support.",
]


def _is_greeting(text: str) -> bool:
    cleaned = (text or "").strip().lower().rstrip("!.,?")
    return cleaned in _GREETINGS


class AssistantAgentService:
    MAX_HISTORY_MESSAGES = 6

    def __init__(self):
        self.tools = [
            get_client_full_profile,
            ask_clients_database,
            ask_facture_database,
            ask_installations_database,
            ask_kits_abonnements_database,
            ask_support_tickets_database,
        ]
        self.tools_by_name = {tool.name: tool for tool in self.tools}

        self.llm = ChatGroq(
            temperature=0,
            model_name=settings.GROQ_MODEL,
            api_key=settings.GROQ_API_KEY,
        )
        self.llm_with_tools = self.llm.bind_tools(self.tools)

    def _get_conversation_history(self, conversation_id):
        if not conversation_id:
            return []

        try:
            conversation = AssistantConversation.objects.get(id=conversation_id)
        except AssistantConversation.DoesNotExist:
            return []

        messages = (
            conversation.messages
            .order_by("-created_at", "-id")[: self.MAX_HISTORY_MESSAGES]
        )
        messages = list(reversed(messages))

        history = []
        for msg in messages:
            role = "human" if msg.role == AssistantMessage.Role.USER else "ai"
            content = msg.content[:500] + "..." if len(msg.content) > 500 else msg.content
            history.append((role, content))
        return history

    def _build_system_prompt(self, ctx, refusal_message: str) -> str:
        return (
            "Tu es un assistant intelligent dédié aux données Starlink (lecture seule). "
            "Appelle OBLIGATOIREMENT l'outil le plus pertinent avec une question autonome "
            "(en résolvant les pronoms grâce à l'historique).\n"
            "Règles de choix d'outil :\n"
            "- get_client_full_profile : récapitulatif global ou fiche complète d'un client.\n"
            "- ask_clients_database : identité, coordonnées, NIF, adresse, province ou commune d'un client.\n"
            "- ask_kits_abonnements_database : kits, forfaits, abonnements et équipements associés.\n"
            "- ask_facture_database : factures, paiements, soldes et montants impayés.\n"
            "- ask_installations_database : installations, équipements, surveys et validations.\n"
            "- ask_support_tickets_database : tickets de support, déclarations et suivi des incidents.\n"
            "N'invente aucune donnée et n'expose jamais de données secrètes ou sensibles (mots de passe, PIN, OTP, payloads). "
            f"Si la question est hors périmètre ou non autorisée, réponds exactement : {refusal_message}"
        )

    def run(self, user_question: str, conversation_id: str | None = None, user=None) -> str:
        cleaned_question = validate_message(user_question)
        refusal_message = get_refusal_message()

        if _is_greeting(cleaned_question):
            return _GREETING_REPLIES[0]

        token = current_assistant_user.set(user)

        try:
            messages = [
                SystemMessage(content=self._build_system_prompt(None, refusal_message))
            ]

            if conversation_id:
                for role, content in self._get_conversation_history(conversation_id):
                    if role == "human":
                        messages.append(HumanMessage(content=content))
                    else:
                        messages.append(AIMessage(content=content))

            messages.append(HumanMessage(content=cleaned_question))

            response = self.llm_with_tools.invoke(messages)

            if response.tool_calls:
                tool_call = response.tool_calls[0]
                selected_tool = self.tools_by_name.get(tool_call["name"])

                if selected_tool:
                    try:
                        tool_output = selected_tool.invoke(tool_call["args"])
                    except PermissionDeniedSQLError as exc:
                        return str(exc)

                    tool_output_str = str(tool_output)

                    # Si l'outil a déjà renvoyé un message de refus explicite, on le retourne directement
                    if tool_output_str.strip() == refusal_message:
                        return refusal_message

                    # Synthèse finale par le LLM à partir du résultat de l'outil
                    messages.append(response)
                    messages.append(
                        ToolMessage(
                            content=tool_output_str,
                            tool_call_id=tool_call["id"],
                        )
                    )
                    final_response = self.llm.invoke(messages)
                    if final_response.content and final_response.content.strip():
                        return final_response.content.strip()
                    return tool_output_str

            if response.content and response.content.strip():
                return response.content.strip()

            return refusal_message
        finally:
            current_assistant_user.reset(token)