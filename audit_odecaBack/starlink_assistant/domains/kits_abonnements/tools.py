import logging

from langchain.tools import tool
from starlink_assistant.domains.domain import _ask_domain_database

logger = logging.getLogger(__name__)


@tool
def ask_kits_abonnements_database(question: str) -> str:

    """
        À utiliser uniquement pour les kits, les forfaits, les abonnements et leurs paiements.
    """

    return _ask_domain_database(question, "kits_abonnements")