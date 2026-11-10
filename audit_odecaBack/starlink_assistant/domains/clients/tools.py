import logging
from langchain.tools import tool
from starlink_assistant.core.vanna_client import get_vanna_client 

logger = logging.getLogger(__name__)

@tool
def ask_clients_database(question: str) -> str:

    """
        À utiliser UNIQUEMENT pour les questions concernant les clients, 
        leurs réclamations, leurs tickets de support, les canaux de contact 
        et la localisation géographique (communes, provinces, collines).
    """

    if not question or not question.strip():
        return "Veuillez fournir une question valide sur les clients."

    try:
        vn = get_vanna_client("clients")
        
        sql_query = vn.generate_sql(question=question)
        
        if not sql_query or not sql_query.strip():
            return "Une erreur s'est produite lors de la demande sur les informations client."

        logger.info(f"SQL généré (Clients) : {sql_query}")

        sql_cleaned = sql_query.strip().lower()
        
        if not sql_cleaned.startswith(("select", "with")):
            return f"Je ne peux pas répondre à cette question avec les données actuelles."

        df = vn.run_sql(sql=sql_query)
        
        if df is None or df.empty:
            return "Aucune donnée client correspondante n'a été trouvée."
            
        return df.to_json(orient="records", date_format="iso", force_ascii=False)
        
    except Exception as e:
        logger.error(f"Erreur SQL/Vanna (Clients) : {str(e)}")
        return f"Erreur lors de l'interrogation de la base clients. Détail : {str(e)}"