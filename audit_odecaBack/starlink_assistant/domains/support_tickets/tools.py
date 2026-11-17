import logging

from langchain.tools import tool
from starlink_assistant.domains.domain import _ask_domain_database

logger = logging.getLogger(__name__)


@tool
def ask_support_tickets_database(question: str) -> str:
    
    """
        À utiliser uniquement pour les demandes de support, les déclarations, les tickets et leur suivi.
    """

    return _ask_domain_database(question, "support_tickets")