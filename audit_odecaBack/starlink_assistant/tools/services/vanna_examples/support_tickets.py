EXAMPLES = [
    {
        "question": "Affiche les demandes de support les plus recentes",
        "sql": 'SELECT * FROM "starlink"."starlink_support_client_request" ORDER BY id DESC LIMIT 100;',
    },
    {
        "question": "Affiche les declarations de clients les plus recentes",
        "sql": 'SELECT id, sujet, commentaire, date_creation, declaration_statut_id FROM "starlink"."starlink_declaration" ORDER BY date_creation DESC LIMIT 100;',
    },
    {
        "question": "Quels tickets de support Starlink sont encore à traiter ?",
        "sql": 'SELECT r.id, r.date_contact, r.date_insertion, s.description AS statut FROM "starlink"."starlink_support_client_request" AS r JOIN "starlink"."starlink_support_status" AS s ON s.statut_id = r.statut WHERE s.description = \'En attente\' ORDER BY r.date_insertion DESC LIMIT 100;',
    },
]