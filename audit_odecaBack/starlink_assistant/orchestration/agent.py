from django.conf import settings
from langchain_groq import ChatGroq
from starlink_assistant.core.vanna_client import get_refusal_message
from starlink_assistant.domains.clients.tools import ask_clients_database
from starlink_assistant.domains.facture.tools import ask_facture_database
from starlink_assistant.domains.installations.tools import ask_installations_database
from starlink_assistant.domains.kits_abonnements.tools import ask_kits_abonnements_database
from starlink_assistant.domains.stock.tools import ask_stock_database
from starlink_assistant.domains.support_tickets.tools import ask_support_tickets_database
from starlink_assistant.models import AssistantConversation, AssistantMessage


# Salutations reconnues : l'assistant répond directement sans appeler d'outil
_GREETINGS = {
    "bonjour", "bonsoir", "salut", "hello", "hey", "coucou",
    "bonjour!", "bonsoir!", "salut!", "hello!", "hey!", "coucou!",
    "bonjour.", "bonsoir.", "salut.", "hello.", "hey.", "coucou.",
    "bnj", "bsr", "slt",
}


def _is_greeting(text: str) -> bool:
    """Détecte si le message est une salutation simple."""
    cleaned = text.strip().lower().rstrip("!.,?")
    return cleaned in _GREETINGS


_GREETING_REPLIES = [
    "Bonjour ! Comment puis-je vous aider aujourd'hui ?",
    "Bonjour ! Je suis votre assistant Starlink. Que souhaitez-vous savoir ?",
    "Hello ! Je peux vous renseigner sur les factures, clients, stock ou support. Que voulez-vous ?",
    "Bonjour ! Posez-moi vos questions sur les données Starlink et Nyakiriza.",
]


class AssistantAgentService:
    MAX_HISTORY_MESSAGES = 20

    def __init__(self):

        self.tools = [
            ask_clients_database,
            ask_facture_database,
            ask_installations_database,
            ask_kits_abonnements_database,
            ask_stock_database,
            ask_support_tickets_database,
        ]

        self.llm = ChatGroq(
            temperature=0,
            model_name=settings.GROQ_MODEL,
            api_key=settings.GROQ_API_KEY
        )
        self.llm_with_tools = self.llm.bind_tools(self.tools)

    def _get_conversation_history(self, conversation_id):
        """
        Récupère les messages précédents d'une conversation pour la mémoire
        contextuelle. Retourne une liste de tuples (role, content) compatibles
        avec LangChain (role: 'human' ou 'ai').
        """
        if not conversation_id:
            return []

        try:
            conversation = AssistantConversation.objects.get(id=conversation_id)
        except AssistantConversation.DoesNotExist:
            return []

        # Récupère les derniers messages, limités à MAX_HISTORY_MESSAGES
        messages = (
            conversation.messages
            .order_by("-created_at", "-id")[: self.MAX_HISTORY_MESSAGES]
        )
        # Inverse pour ordre chronologique (plus ancien en premier)
        messages = list(reversed(messages))

        history = []
        for msg in messages:
            role = "human" if msg.role == AssistantMessage.Role.USER else "ai"
            history.append((role, msg.content))
        return history

    def run(self, user_question: str, conversation_id: str | None = None) -> str:
        refusal_message = get_refusal_message()

        # Réponse directe pour les salutations (pas d'appel d'outil)
        if _is_greeting(user_question):
            return _GREETING_REPLIES[0]

        messages = [
            (
                "system",
                "Tu réponds uniquement aux questions sur les données Starlink et Nyakiriza "
                "disponibles via les outils correspondants. Pour toute question "
                "dans ce périmètre, utilise l'outil correspondant et restitue uniquement les "
                "informations qu'il retourne. Pour toute question sur des tickets ou des demandes de support, "
                "appelle ask_support_tickets_database. Pour les stocks et mouvements d'équipements, "
                "appelle ask_stock_database. "
                "N'utilise jamais tes connaissances générales, "
                "n'invente aucune donnée et ne réponds pas directement. Si la question est "
                f"hors périmètre ou qu'aucun outil ne peut y répondre, réponds exactement : {refusal_message}",
            ),
        ]

        # Injection de la mémoire conversationnelle
        if conversation_id:
            history = self._get_conversation_history(conversation_id)
            messages.extend(history)

        messages.append(("human", user_question))

        response = self.llm_with_tools.invoke(messages)

        if response.tool_calls:
            for tool_call in response.tool_calls:
                selected_tool = next((t for t in self.tools if t.name == tool_call["name"]), None)
                if selected_tool:
                    tool_output = selected_tool.invoke(tool_call["args"])
                    return str(tool_output)

        # Aucun outil appelé : laisser le LLM répondre naturellement
        if response.content and response.content.strip():
            return response.content.strip()

        return refusal_message
