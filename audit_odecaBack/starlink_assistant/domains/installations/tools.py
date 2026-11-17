import logging

from langchain.tools import tool
from starlink_assistant.domains.domain import _ask_domain_database

logger = logging.getLogger(__name__)


@tool
def ask_installations_database(question: str) -> str:

    """
        À utiliser uniquement pour les installations, les équipements, les surveys et leur validation.
    """

    return _ask_domain_database(question, "installations")
