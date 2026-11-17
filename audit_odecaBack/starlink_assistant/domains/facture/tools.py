import logging
from langchain.tools import tool
from starlink_assistant.domains.domain import _ask_domain_database

logger = logging.getLogger(__name__)

@tool
def ask_facture_database(question: str) -> str:
    
    """
        À utiliser UNIQUEMENT pour les questions financières : 
        les factures, les paiements, les montants en BIF, les impayés, 
        les statuts de paiement et la comptabilité des clients.
    """

    return _ask_domain_database(question, "facture")
