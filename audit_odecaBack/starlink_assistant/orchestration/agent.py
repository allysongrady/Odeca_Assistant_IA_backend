from django.conf import settings
from langchain_groq import ChatGroq
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from starlink_assistant.core.sql_permissions import current_assistant_user
from starlink_assistant.core.vanna_client import get_refusal_message, PermissionDeniedSQLError
from starlink_assistant.domains.client_full_profil import get_client_full_profile
from starlink_assistant.domains.clients.tools import ask_clients_database
from starlink_assistant.domains.facture.tools import ask_facture_database
from starlink_assistant.domains.installations.tools import ask_installations_database
from starlink_assistant.domains.kits_abonnements.tools import ask_kits_abonnements_database
from starlink_assistant.domains.support_tickets.tools import ask_support_tickets_database
from starlink_assistant.models import AssistantConversation, AssistantMessage


_GREETINGS = {
    "bonjour", "bonsoir", "salut", "hello", "hey", "coucou",
    "bonjour!", "bonsoir!", "salut!", "hello!", "hey!", "coucou!",
    "bonjour.", "bonsoir.", "salut.", "hello.", "hey.", "coucou.",
    "bnj", "bsr", "slt",
}

def _is_greeting(text: str) -> bool:
    cleaned = text.strip().lower().rstrip("!.,?")
    return cleaned in _GREETINGS

_GREETING_REPLIES = [
    "Bonjour ! Comment puis-je vous aider aujourd'hui ?",
    "Bonjour ! Je suis votre assistant Starlink. Que souhaitez-vous savoir ?",
    "Hello ! Je peux vous renseigner sur les factures, clients, stock ou support. Que voulez-vous ?",
    "Bonjour ! Posez-moi vos questions sur les données Starlink et Nyakiriza.",
]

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
        self.tools_by_name = {t.name: t for t in self.tools}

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

    def run(self, user_question: str, conversation_id: str | None = None, user=None) -> str:
        refusal_message = get_refusal_message()

        if _is_greeting(user_question):
            return _GREETING_REPLIES[0]

        token = current_assistant_user.set(user)

        try:

            messages = [
                SystemMessage(
                    content=(
                        "Tu es un assistant intelligent dédié aux données Starlink. "
                        "Appelle OBLIGATOIREMENT l'outil le plus pertinent avec une question autonome "
                        "(en résolvant les pronoms grâce à l'historique).\n"
                        "Règles de choix d'outil :\n"
                        "- get_client_full_profile : dès que l'utilisateur demande toutes les informations, "
                        "un récapitulatif global, une fiche complète ou tout ce qu'on sait sur un client.\n"
                        "- ask_clients_database : uniquement identité, coordonnées, NIF, adresse, province d'un client.\n"
                        "- ask_kits_abonnements_database : uniquement kits Starlink, service_line, abonnements.\n"
                        "- ask_facture_database : uniquement factures, paiements, montants payés/impayés, soldes.\n"
                        "- ask_installations_database : uniquement installations, techniciens, validations.\n"
                        "- ask_support_tickets_database : uniquement tickets de support, incidents.\n"
                        "N'invente aucune donnée. "
                        f"Si la question est hors périmètre, réponds exactement : {refusal_message}"
                    )
                )
            ]

            if conversation_id:
                for role, content in self._get_conversation_history(conversation_id):
                    if role == "human":
                        messages.append(HumanMessage(content=content))
                    else:
                        messages.append(AIMessage(content=content))

            messages.append(HumanMessage(content=user_question))
            
            response = self.llm_with_tools.invoke(messages)

            if response.tool_calls:
                tool_call = response.tool_calls[0]
                selected_tool = self.tools_by_name.get(tool_call["name"])

                if selected_tool:
                    try:
                        return str(selected_tool.invoke(tool_call["args"]))
                    except PermissionDeniedSQLError as exc:
                        return str(exc)

            if response.content and response.content.strip():
                return response.content.strip()

            return refusal_message
        finally:
            current_assistant_user.reset(token)