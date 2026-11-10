# from assistant_ai.core.exceptions import OrchestrationError
# from assistant_ai.orchestration.context import AssistantContext
# from assistant_ai.orchestration.policies import validate_message
# from assistant_ai.orchestration.schemas import AssistantResult
# from assistant_ai.orchestration.agent import get_agent


# class AssistantOrchestrator:

#     def run(self, message: str, conversation_id: str | None = None) -> dict:
#         """
#         Exécute une requête utilisateur via l'agent LangChain.

#         conversation_id est réservé à l'ajout ultérieur
#         d'une véritable gestion de l'historique.
#         """
#         normalized_message = validate_message(message)

#         try:
#             agent = get_agent()

#             result = agent.invoke(
#                 {
#                     "messages": [
#                         {
#                             "role": "user",
#                             "content": normalized_message,
#                         }
#                     ]
#                 }
#             )

#             messages = result.get("messages", [])

#             if not messages:
#                 raise OrchestrationError(
#                     "L'agent n'a retourné aucun message."
#                 )

#             content = messages[-1].content

#             # Certains modèles peuvent renvoyer un contenu
#             # constitué de plusieurs blocs.
#             if isinstance(content, list):
#                 content = "\n".join(
#                     str(block["text"])
#                     for block in content
#                     if isinstance(block, dict)
#                     and block.get("type") == "text"
#                 )

#             if not isinstance(content, str) or not content.strip():
#                 raise OrchestrationError(
#                     "L'agent a retourné une réponse vide."
#                 )

#             return {
#                 "message": content,
#                 "conversation_id": conversation_id,
#             }
        
#         except OrchestrationError:
#             raise

#         except Exception as exc:
#             # Ne pas transmettre les détails internes,
#             # les clés ou les informations sensibles au client.
#             raise OrchestrationError(
#                 "Le moteur IA n'a pas pu traiter la demande."
#             ) from exc



# Appeler l'outil Text-to-SQL
from starlink_assistant.tools.services.vanna_query import execute_text_to_sql

# Exemple d'entraînement initial au démarrage (à faire une fois ou via un script d'init)
# train_vanna_with_schema("CREATE TABLE users (id INT, name VARCHAR(100), email VARCHAR(100));")

def handle_user_request(user_prompt: str, domain: str = "billing"):

    result = execute_text_to_sql(user_prompt, domain)
    return result