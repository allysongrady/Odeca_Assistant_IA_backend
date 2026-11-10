import logging
from langchain.tools import tool
from starlink_assistant.core.vanna_client import get_vanna_client

logger = logging.getLogger(__name__)

@tool
def ask_facture_database(question: str) -> str:
    
    """
        À utiliser UNIQUEMENT pour les questions financières : 
        les factures, les paiements, les montants en BIF, les impayés, 
        les statuts de paiement et la comptabilité des clients.
    """

    if not question or not question.strip():
        return "Veuillez fournir une question financière valide."
        
    try:

        vn_client = get_vanna_client("facture")

        prompt_contexte = f"Domaine Facturation et Paiements : {question}"
        sql_query = vn_client.generate_sql(question=prompt_contexte)
        
        if not sql_query or not sql_query.strip():
            return "Je n'ai pas pu générer de requête SQL pour cette demande financière."

        logger.info(f"SQL généré (Billing) : {sql_query}")

        if not sql_query.strip().lower().startswith(("select", "with")):
            return (
                "Vanna n'a pas généré de requête SQL exploitable. "
                "Le schéma récupéré ne contient peut-être pas assez d'informations pour cette demande."
            )

        df = vn_client.run_sql(sql=sql_query)
        
        if df is None or df.empty:
            return "Aucune donnée financière correspondante n'a été trouvée."
            
        return df.to_json(orient="records", date_format="iso", force_ascii=False)
        
    except Exception as e:
        logger.error(f"Erreur SQL/Vanna (Billing) : {str(e)}")
        return f"Erreur lors de l'interrogation de la base financière. Détail : {str(e)}"