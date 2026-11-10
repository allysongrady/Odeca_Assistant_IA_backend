EXAMPLES = [
    {
        "question": "Affiche la liste des clients Starlink",
        "sql": 'SELECT id, nom, telephone, email, code FROM "starlink"."starlink_client" ORDER BY nom LIMIT 100;',
    },
    {
        "question": "Affiche les declarations les plus recentes avec leur statut",
        "sql": 'SELECT d.id, d.sujet, d.date_creation, s.description AS statut FROM "starlink"."starlink_declaration" AS d JOIN "starlink"."starlink_declaration_statut" AS s ON d.declaration_statut_id = s.id ORDER BY d.date_creation DESC LIMIT 100;',
    },
]