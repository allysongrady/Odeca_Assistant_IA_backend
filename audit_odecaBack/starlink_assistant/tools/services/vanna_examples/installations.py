EXAMPLES = [
    {
        "question": "Affiche les installations Starlink les plus recentes",
        "sql": 'SELECT * FROM "starlink"."starlink_installation" ORDER BY date_insertion DESC LIMIT 100;',
    },
    {
        "question": "Affiche les validations des installations",
        "sql": 'SELECT * FROM "starlink"."starlink_installation_validation" LIMIT 100;',
    },
]