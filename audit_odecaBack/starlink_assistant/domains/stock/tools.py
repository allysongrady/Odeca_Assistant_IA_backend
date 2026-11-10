import logging

from langchain.tools import tool

from starlink_assistant.core.vanna_client import get_vanna_client

logger = logging.getLogger(__name__)


@tool
def ask_stock_database(question: str) -> str:
    
    """
        À utiliser uniquement pour le stock, les mouvements et les quantités disponibles.
    """

    if not question or not question.strip():
        return "Veuillez fournir une question valide sur le stock."

    try:
        vn = get_vanna_client("stock")
        sql_query = vn.generate_sql(question=f"Domaine Stock : {question}")

        if not sql_query or not sql_query.strip():
            return "Je n'ai pas pu générer de requête pour cette demande sur le stock."

        logger.info("SQL généré (Stock) : %s", sql_query)

        if not sql_query.strip().lower().startswith(("select", "with")):
            return "Je ne peux pas répondre à cette question avec les données de stock disponibles."

        df = vn.run_sql(sql=sql_query)
        if df is None or df.empty:
            return "Aucune donnée de stock correspondante n'a été trouvée."

        return df.to_json(
            orient="records",
            date_format="iso",
            force_ascii=False
        )
    except Exception as exc:
        logger.error("Erreur SQL/Vanna (Stock) : %s", exc)
        return f"Erreur lors de l'interrogation du stock. Détail : {exc}"
