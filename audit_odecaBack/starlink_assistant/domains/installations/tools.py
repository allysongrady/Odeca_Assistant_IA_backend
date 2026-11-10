import logging

from langchain.tools import tool

from starlink_assistant.core.vanna_client import get_vanna_client

logger = logging.getLogger(__name__)


@tool
def ask_installations_database(question: str) -> str:

    """
        À utiliser uniquement pour les installations, les équipements, les surveys et leur validation.
    """

    if not question or not question.strip():
        return "Veuillez fournir une question valide sur les installations."

    try:
        vn = get_vanna_client("installations")
        sql_query = vn.generate_sql(
            question=f"Domaine Installations Starlink : {question}"
        )

        if not sql_query or not sql_query.strip():
            return "Je n'ai pas pu générer de requête pour cette demande sur les installations."

        logger.info("SQL généré (Installations) : %s", sql_query)

        if not sql_query.strip().lower().startswith(("select", "with")):
            return "Je ne peux pas répondre à cette question avec les données d'installation disponibles."

        df = vn.run_sql(sql=sql_query)
        if df is None or df.empty:
            return "Aucune donnée d'installation correspondante n'a été trouvée."

        return df.to_json(
            orient="records",
            date_format="iso",
            force_ascii=False
        )
    except Exception as exc:
        logger.error("Erreur SQL/Vanna (Installations) : %s", exc)
        return f"Erreur lors de l'interrogation des installations. Détail : {exc}"
