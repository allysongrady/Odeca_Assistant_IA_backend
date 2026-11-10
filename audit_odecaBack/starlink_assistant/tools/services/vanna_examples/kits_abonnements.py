EXAMPLES = [
    {
        "question": "Affiche les kits et abonnements Starlink des clients",
        "sql": 'SELECT * FROM "starlink"."starlink_client_kit_abonnement" LIMIT 100;',
    },
    {
        "question": "Affiche les types de kits disponibles",
        "sql": 'SELECT * FROM "starlink"."starlink_type_kit" ORDER BY id;',
    },
]