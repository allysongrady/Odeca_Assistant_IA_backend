from django.conf import settings
from langchain_groq import ChatGroq
from starlink_assistant.core.vanna_client import get_refusal_message
from starlink_assistant.tools.vanna.vanna_tools import (
    ask_billing_database,
    ask_installations_database,
    ask_kits_abonnements_database,
    ask_nyakiriza_database,
    ask_starlink_client_database,
    ask_stock_database,
    ask_support_tickets_database,
)

class AssistantAgentService:
    def __init__(self):

        self.tools = [
            ask_billing_database,
            ask_starlink_client_database,
            ask_installations_database,
            ask_kits_abonnements_database,
            ask_stock_database,
            ask_support_tickets_database,
            ask_nyakiriza_database,
        ]
        
        self.llm = ChatGroq(
            temperature=0,
            model_name=settings.GROQ_MODEL,
            api_key=settings.GROQ_API_KEY
        )
        self.llm_with_tools = self.llm.bind_tools(self.tools)

    def run(self, user_question: str) -> str:
        refusal_message = get_refusal_message()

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
            ("human", user_question)
        ]
        
        response = self.llm_with_tools.invoke(messages)
        
        if response.tool_calls:
            for tool_call in response.tool_calls:
                selected_tool = next((t for t in self.tools if t.name == tool_call["name"]), None)
                if selected_tool:
                    tool_output = selected_tool.invoke(tool_call["args"])
                    return str(tool_output)
                    
        return refusal_message
