import json
import contextvars
from concurrent.futures import ThreadPoolExecutor
from langchain_core.tools import tool
from starlink_assistant.core.sql_permissions import (
    current_assistant_user,
    get_user_allowed_tables,
)   
from starlink_assistant.domains.clients.tools import ask_clients_database
from starlink_assistant.domains.facture.tools import ask_facture_database
from starlink_assistant.domains.installations.tools import ask_installations_database
from starlink_assistant.domains.kits_abonnements.tools import ask_kits_abonnements_database
from starlink_assistant.domains.support_tickets.tools import ask_support_tickets_database


SECTION_MAIN_TABLE = {
    "identity": "starlink_client",
    "kits": "starlink_client_kit_abonnement",
    "invoices": "starlink_facture",
    "installations": "starlink_installation",
    "support": "starlink_declaration",
}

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

    user = current_assistant_user.get()
    allowed_tables = get_user_allowed_tables(user)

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

    sections: dict[str, dict] = {}
    authorized_tasks = []

    for key, fn, domain_question in domain_tasks:
        main_table = SECTION_MAIN_TABLE[key]
        if allowed_tables is not None and main_table not in allowed_tables:
            sections[key] = {
                "status": "forbidden",
                "message": f"Accès non autorisé pour le module '{main_table}'.",
                "total": 0,
                "rows": [],
                "truncated": False,
            }
        else:
            authorized_tasks.append((key, fn, domain_question))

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

    if authorized_tasks:
        tasks_with_ctx = [(contextvars.copy_context(), task) for task in authorized_tasks]

        def run_in_context(item):
            ctx, task = item
            return ctx.run(call_domain, task)

        with ThreadPoolExecutor(max_workers=len(authorized_tasks)) as executor:
            for key, section_data in executor.map(run_in_context, tasks_with_ctx):
                sections[key] = section_data

    ordered_sections = {key: sections[key] for key, _, _ in domain_tasks if key in sections}

    payload = {
        "__type__": "client_360_report",
        "client_identifier": client_identifier,
        "sections": ordered_sections,
    }
    return json.dumps(payload, ensure_ascii=False)