import logging
from langchain.tools import tool
from starlink_assistant.domains.domain import _ask_domain_database

logger = logging.getLogger(__name__)

@tool
def ask_clients_database(question: str) -> str:

    """
        À utiliser UNIQUEMENT pour les questions concernant les clients, 
        leurs réclamations, leurs tickets de support, les canaux de contact 
        et la localisation géographique (communes, provinces, collines).
    """

    return _ask_domain_database(question, "clients")