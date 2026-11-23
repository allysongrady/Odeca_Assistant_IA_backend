from contextvars import ContextVar
from django.db import connection
from starlink_assistant.utils import extract_tables_from_sql

current_assistant_user: ContextVar = ContextVar("current_assistant_user", default=None)

TABLE_TO_ROUTE_PATHS: dict[str, set[str]] = {
    # Clients
    "starlink_client": {"/starlink/clients/", "/starlink/dashboard_global/clients"},
    "starlink_nature_client": {"/starlink/clients/", "/starlink/dashboard_global/clients"},

    # Kits & Abonnements
    "starlink_client_kit_abonnement": {
        "/starlink/abonnement/",
        "/starlink/autre_abonnement/",
        "/starlink/commandestock/",
        "/starlink/mouvementstock/",
        "/starlink/equipementsstock/",
    },
    "starlink_type_kit": {
        "/starlink/abonnement/",
        "/starlink/autre_abonnement/",
        "/starlink/commandestock/",
        "/starlink/mouvementstock/",
        "/starlink/equipementsstock/",
    },
    "starlink_type_abonnement": {"/starlink/abonnement/", "/starlink/autre_abonnement/"},

    # Factures & Proforma
    "starlink_facture": {"/starlink/facturations/", "/starlink/proforma/"},
    "starlink_facture_statut": {"/starlink/facturations/", "/starlink/proforma/"},
    "starlink_facture_type": {"/starlink/facturations/", "/starlink/proforma/"},

    # Paiements & Recouvrements
    "starlink_abonnement_paiement": {
        "/starlink/payement/",
        "/starlink/payement_esp/",
        "/starlink/facturations/",
        "/starlink/recouvrements/",
    },
    "starlink_statut_validation_paiement": {
        "/starlink/payement/",
        "/starlink/payement_esp/",
        "/starlink/facturations/",
        "/starlink/recouvrements/",
    },
    "starlink_recouvrement": {"/starlink/recouvrements/", "/starlink/facturations/"},
    "starlink_type_recouvrement": {"/starlink/recouvrements/", "/starlink/facturations/"},

    # Installations & Missions terrain
    "starlink_installation": {
        "/starlink/odk/installation/",
        "/starlink/odk/survey",
        "/starlink/missionterrain/",
    },

    # Tickets de support
    "starlink_declaration": {"/starlink/declaration/"},
    "starlink_declaration_statut": {"/starlink/declaration/"},

    # Géographie (accessible à tout utilisateur authentifié)
    "syst_provinces": set(),
    "syst_communes": set(),
    "syst_zones": set(),
    "syst_collines": set(),
}

def _is_admin_user(user) -> bool:
    if getattr(user, "is_superuser", False):
        return True
    profil = getattr(user, "profil_id", None)
    if profil:
        system_code = (getattr(profil, "description", "") or "").strip().upper()
        if system_code in {"ADMIN", "SUPER ADMIN"}:
            return True
    return False


def get_user_allowed_paths(user) -> set[str]:

    """
        Récupère dynamiquement les chemins de routes (module_route.path) autorisés
        pour l'utilisateur depuis public.droit_acces.
    """

    profil_id = getattr(user, "profil_id_id", None)
    fonction_id = getattr(user, "fonction_id_id", None)
    code_societe = getattr(user, "code_societe", None)

    if profil_id is None and fonction_id is None:
        return set()

    conditions = []
    params = []

    if profil_id is not None and fonction_id is not None:
        conditions.append("(da.profil_id = %s AND (da.fonction_id = %s OR da.fonction_id IS NULL))")
        params.extend([profil_id, fonction_id])
    elif profil_id is not None:
        conditions.append("da.profil_id = %s")
        params.append(profil_id)
    else:
        conditions.append("da.fonction_id = %s")
        params.append(fonction_id)

    if code_societe:
        conditions.append("(da.code_societe = %s OR da.code_societe IS NULL OR da.code_societe = '')")
        params.append(code_societe)

    query = f"""
        SELECT DISTINCT mr.path
        FROM public.droit_acces da
        INNER JOIN public.module_route mr ON mr.module_route_id = da.module_route_id
        WHERE {' AND '.join(conditions)}
          AND mr.path IS NOT NULL
    """

    with connection.cursor() as cursor:
        cursor.execute(query, params)
        return {row[0].strip() for row in cursor.fetchall() if row[0]}


def get_user_allowed_tables(user) -> set[str] | None:

    """
        Retourne None si l'utilisateur est super-admin (accès illimité),
        sinon l'ensemble des noms de tables autorisées pour son profil.
    """

    if not user or not getattr(user, "is_authenticated", False):
        return set()

    if _is_admin_user(user):
        return None

    allowed_paths = get_user_allowed_paths(user)
    if not allowed_paths:
        return set()

    allowed_tables: set[str] = set()
    for table, required_paths in TABLE_TO_ROUTE_PATHS.items():
        if not required_paths or (allowed_paths & required_paths):
            allowed_tables.add(table)

    return allowed_tables


def check_sql_permissions(user, sql_query: str) -> tuple[bool, str | None]:
    if not user or not getattr(user, "is_authenticated", False):
        return False, "Authentification requise pour consulter ces données."

    if _is_admin_user(user):
        return True, None

    try:
        tables_requested = extract_tables_from_sql(sql_query)
    except Exception:
        return False, "Requête SQL invalide ou non analysable."

    if not tables_requested:
        return False, "Aucune table cible identifiée dans la requête."

    allowed_paths = get_user_allowed_paths(user)
    if not allowed_paths:
        return False, "Accès refusé : aucun droit d'accès n'est attribué à votre profil."

    for table in tables_requested:
        normalized_table = table.split(".")[-1].strip('"').lower()

        if normalized_table not in TABLE_TO_ROUTE_PATHS:
            return False, f"Accès refusé : la table '{normalized_table}' n'est pas autorisée."

        required_paths = TABLE_TO_ROUTE_PATHS[normalized_table]

        if required_paths and not (allowed_paths & required_paths):
            return (
                False,
                f"Accès refusé : votre profil ne dispose pas des droits requis pour consulter les données de '{normalized_table}'.",
            )

    return True, None