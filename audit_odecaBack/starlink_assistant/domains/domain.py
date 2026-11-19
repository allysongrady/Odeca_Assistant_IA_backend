import logging
from starlink_assistant.utils import normalize_all_text_filters
from starlink_assistant.core.vanna_client import get_refusal_message, get_vanna_client

logger = logging.getLogger(__name__)


def remove_id_columns(df) -> object:
    if df is None or df.empty:
        return df

    id_columns = [col for col in df.columns if "id" in str(col).lower()]
    return df.drop(columns=id_columns, errors="ignore")


def _ask_domain_database(question: str, domain: str) -> str:
    if not question or not question.strip():
        return "Veuillez fournir une question valide."

    try:
        client = get_vanna_client(domain)
        sql_query = client.generate_sql(question=question)
        
        if not sql_query or not sql_query.strip():
            return get_refusal_message()
        if not sql_query.strip().lower().startswith(("select", "with")):
            return get_refusal_message()

        sql_query = normalize_all_text_filters(sql_query)

        result = client.run_sql(sql=sql_query)

        if result is None or result.empty:
            return "Aucune donnée correspondante n'a été trouvée."
        
        result_clean = remove_id_columns(result)

        return result_clean.to_json(
            orient="records",
            date_format="iso",
            force_ascii=False
        )
    except Exception:
        logger.exception("Erreur d'interrogation Vanna pour le domaine %s", domain)
        return "Une erreur est survenue pendant l'interrogation des données."
