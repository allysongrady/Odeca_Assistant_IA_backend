import logging

from langchain.tools import tool

from starlink_assistant.core.vanna_client import get_vanna_client

logger = logging.getLogger(__name__)


@tool
def ask_support_tickets_database(question: str) -> str:
    
    """
        À utiliser uniquement pour les demandes de support, les déclarations, les tickets et leur suivi.
    """

    if not question or not question.strip():
        return "Veuillez fournir une question valide sur le support ou les tickets."

    try:
        vn = get_vanna_client("support_tickets")
        sql_query = vn.generate_sql(question=f"Domaine Support et Tickets Starlink : {question}")

        if not sql_query or not sql_query.strip():
            return "Je n'ai pas pu générer de requête pour cette demande de support ou de ticket."

        logger.info("SQL généré (Support/Tickets) : %s", sql_query)

        if not sql_query.strip().lower().startswith(("select", "with")):
            return "Je ne peux pas répondre à cette question avec les données de support disponibles."

        df = vn.run_sql(sql=sql_query)
        if df is None or df.empty:
            return "Aucune donnée de support ou de ticket correspondante n'a été trouvée."

        return df.to_json(
            orient="records",
            date_format="iso",
            force_ascii=False
        )
    except Exception as exc:
        logger.error("Erreur SQL/Vanna (Support/Tickets) : %s", exc)
        return f"Erreur lors de l'interrogation du support et des tickets. Détail : {exc}"
