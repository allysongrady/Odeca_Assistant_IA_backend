EXAMPLES = [
    {
        "question": "Affiche les 20 factures les plus recentes",
        "sql": 'SELECT * FROM "starlink"."starlink_facture" ORDER BY date_insertion DESC LIMIT 20;',
    },
    {
        "question": "Liste les factures dont le paiement n'est pas encore enregistre",
        "sql": 'SELECT num_facture, montant, date_echeance FROM "starlink"."starlink_facture" WHERE date_paiement IS NULL ORDER BY date_echeance;',
    },
]