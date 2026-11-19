import json
from concurrent.futures import ThreadPoolExecutor
from langchain_core.tools import tool
from starlink_assistant.domains.clients.tools import ask_clients_database
from starlink_assistant.domains.facture.tools import ask_facture_database
from starlink_assistant.domains.installations.tools import ask_installations_database
from starlink_assistant.domains.kits_abonnements.tools import ask_kits_abonnements_database
from starlink_assistant.domains.support_tickets.tools import ask_support_tickets_database


def _parse_domain_json(raw_text: str) -> dict:

    """
        Transforme la réponse brute d'un outil en objet structuré pour le frontend.
    """
    
    try:
        data = json.loads(raw_text)
        if isinstance(data, list):
            return {
                "status": "ok" if len(data) > 0 else "empty",
                "total": len(data),
                "rows": data[:50],
                "truncated": len(data) > 50,
            }
    except (ValueError, TypeError):
        pass

    lowered = raw_text.lower()
    if "aucune donnée" in lowered or "aucun enregistrement" in lowered:
        return {"status": "empty", "total": 0, "rows": [], "truncated": False}

    if "erreur" in lowered:
        return {
            "status": "error",
            "message": raw_text,
            "total": 0,
            "rows": [],
            "truncated": False,
        }

    return {
        "status": "text",
        "message": raw_text,
        "total": 0,
        "rows": [],
        "truncated": False,
    }


@tool
def get_client_full_profile(client_identifier: str) -> str:

    """
        À utiliser UNIQUEMENT lorsqu'on demande une vue d'ensemble, un récapitulatif,
        un dossier complet, une fiche complète ou toutes les informations disponibles
        sur un client spécifique (ex: 'toutes les infos sur...', 'tout savoir sur...',
        'fiche complète de...', 'bilan du client...').
        Paramètre client_identifier : le nom, le code (CLI...) ou le code_new du client.
    """

    domain_tasks = [
        (
            "identity",
            ask_clients_database,
            f"Donne toutes les informations personnelles, codes, contacts et localisation complète du client {client_identifier}",
        ),
        (
            "kits",
            ask_kits_abonnements_database,
            f"Liste tous les kits Starlink et abonnements du client {client_identifier}",
        ),
        (
            "invoices",
            ask_facture_database,
            f"Donne le total facturé (starlink_facture), le total payé (starlink_abonnement_paiement par client_id) et la liste des factures et paiements du client {client_identifier}",
        ),
        (
            "installations",
            ask_installations_database,
            f"Liste toutes les installations techniques du client {client_identifier}",
        ),
        (
            "support",
            ask_support_tickets_database,
            f"Liste tous les tickets de support du client {client_identifier}",
        ),
    ]

    def call_domain(task):
        key, fn, domain_question = task
        try:
            raw = str(fn.invoke({"question": domain_question}))
            return key, _parse_domain_json(raw)
        except Exception as e:
            return key, {
                "status": "error",
                "message": str(e),
                "total": 0,
                "rows": [],
                "truncated": False,
            }

    with ThreadPoolExecutor(max_workers=2) as executor:
        sections = dict(executor.map(call_domain, domain_tasks))

    payload = {
        "__type__": "client_360_report",
        "client_identifier": client_identifier,
        "sections": sections,
    }
    return json.dumps(payload, ensure_ascii=False)