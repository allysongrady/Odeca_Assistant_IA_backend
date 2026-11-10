import logging

from langchain.tools import tool

from starlink_assistant.core.vanna_client import get_vanna_client

logger = logging.getLogger(__name__)


@tool
def ask_kits_abonnements_database(question: str) -> str:

    """
        À utiliser uniquement pour les kits, les forfaits, les abonnements et leurs paiements.
    """
    
    if not question or not question.strip():
        return "Veuillez fournir une question valide sur les kits ou les abonnements."

    try:
        vn = get_vanna_client("kits_abonnements")
        sql_query = vn.generate_sql(question=f"Domaine Kits et Abonnements Starlink : {question}")

        if not sql_query or not sql_query.strip():
            return "Je n'ai pas pu générer de requête pour cette demande sur les kits ou abonnements."

        logger.info("SQL généré (Kits/Abonnements) : %s", sql_query)

        if not sql_query.strip().lower().startswith(("select", "with")):
            return "Je ne peux pas répondre à cette question avec les données de kits et abonnements disponibles."

        df = vn.run_sql(sql=sql_query)
        if df is None or df.empty:
            return "Aucune donnée de kit ou d'abonnement correspondante n'a été trouvée."

        return df.to_json(
            orient="records",
            date_format="iso",
            force_ascii=False
        )
    except Exception as exc:
        logger.error("Erreur SQL/Vanna (Kits/Abonnements) : %s", exc)
        return f"Erreur lors de l'interrogation des kits et abonnements. Détail : {exc}"
