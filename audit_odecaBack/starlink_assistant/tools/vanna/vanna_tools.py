import logging

from langchain.tools import tool
from starlink_assistant.core.vanna_client import get_refusal_message, get_vanna_client

logger = logging.getLogger(__name__)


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

        result = client.run_sql(sql=sql_query)
        if result is None or result.empty:
            return "Aucune donnée correspondante n'a été trouvée."
        return result.to_json(orient="records", date_format="iso", force_ascii=False)
    except Exception:
        logger.exception("Erreur d'interrogation Vanna pour le domaine %s", domain)
        return "Une erreur est survenue pendant l'interrogation des données."


@tool
def ask_billing_database(question: str) -> str:

    """
        Interroge les factures, proformas, échéances et paiements Starlink.
    """

    return _ask_domain_database(question, "facture")


@tool
def ask_starlink_client_database(question: str) -> str:

    """
        Répond aux questions sur les clients Starlink, leurs coordonnées,
        et déclarations.
        Cet outil ne consulte que les tables du domaine clients.
    """

    return _ask_domain_database(question, "clients")


@tool
def ask_stock_database(question: str) -> str:
    """Interroge les stocks, commandes et mouvements du domaine Nyakiriza."""
    return _ask_domain_database(question, "stock")


@tool
def ask_installations_database(question: str) -> str:
    """Interroge les installations et validations Starlink."""
    return _ask_domain_database(question, "installations")


@tool
def ask_kits_abonnements_database(question: str) -> str:
    """Interroge les kits et abonnements Starlink."""
    return _ask_domain_database(question, "kits_abonnements")


@tool
def ask_support_tickets_database(question: str) -> str:
    """Interroge les tickets et demandes de support Starlink, notamment leurs statuts."""
    return _ask_domain_database(question, "support_tickets")


@tool
def ask_nyakiriza_database(question: str) -> str:
    """Interroge les installations, agents, sites, équipements et projets Nyakiriza."""
    return _ask_domain_database(question, "nyakiriza")