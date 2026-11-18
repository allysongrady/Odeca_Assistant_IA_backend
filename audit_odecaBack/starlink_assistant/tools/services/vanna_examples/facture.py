EXAMPLES = [
    {
        "question": "Affiche les 20 factures les plus recentes",
        "sql": 'SELECT f.id, f.num_facture, COALESCE(c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, f.montant, f.date_insertion, f.date_echeance, fs.description AS statut, ft.description AS type_facture FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_facture_statut" AS fs ON f.statut_id = fs.id LEFT JOIN "starlink"."starlink_facture_type" AS ft ON f.type_facture_id = ft.id ORDER BY f.date_insertion DESC LIMIT 20;',
    },
    {
        "question": "Liste les factures dont le paiement n'est pas encore enregistre",
        "sql": 'SELECT f.id, f.num_facture, COALESCE(c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, f.montant, f.date_echeance, fs.description AS statut FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_facture_statut" AS fs ON f.statut_id = fs.id WHERE NOT EXISTS (SELECT 1 FROM "starlink"."starlink_abonnement_paiement" AS p WHERE (p.facture_id = f.id OR p.num_facture = f.num_facture) AND COALESCE(p.montant, 0) > 0) ORDER BY f.date_echeance ASC LIMIT 100;',
    },
    {
        "question": "Fais-moi la liste des clients qui ont déjà payé",
        "sql": 'SELECT DISTINCT c.id, c.code, c.code_new, c.nom, c.telephone, c.email FROM "starlink"."starlink_client" AS c JOIN "starlink"."starlink_abonnement_paiement" AS p ON p.client_id = c.id WHERE COALESCE(p.montant, 0) > 0 ORDER BY c.nom;',
    },
    {
        "question": "Fais-moi la liste des clients qui n'ont pas encore payé",
        "sql": 'SELECT c.id, c.code, c.code_new, c.nom, c.telephone, c.email FROM "starlink"."starlink_client" AS c WHERE NOT EXISTS (SELECT 1 FROM "starlink"."starlink_abonnement_paiement" AS p WHERE p.client_id = c.id AND COALESCE(p.montant, 0) > 0) ORDER BY c.nom;',
    },
    {
        "question": "Quelles sont les factures du client CLI-ISP-MBX-00134 ?",
        "sql": 'SELECT f.id, f.num_facture, f.montant, f.date_insertion, f.date_echeance, fs.description AS statut, ft.description AS type_facture FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_facture_statut" AS fs ON f.statut_id = fs.id LEFT JOIN "starlink"."starlink_facture_type" AS ft ON f.type_facture_id = ft.id WHERE c.code ILIKE \'%CLI-ISP-MBX-00134%\' OR c.code_new ILIKE \'%CLI-ISP-MBX-00134%\' OR f.code_client ILIKE \'%CLI-ISP-MBX-00134%\' ORDER BY f.date_insertion DESC;',
    },
    {
        "question": "Quels sont les paiements effectués par le client CLI-ISP-MBX-00134 ?",
        "sql": 'SELECT p.id, COALESCE(c.code, p.code_client) AS code_client, c.nom AS client, p.num_facture, p.montant, p.date_insertion AS date_paiement, p.source, sv.description AS statut_validation FROM "starlink"."starlink_abonnement_paiement" AS p LEFT JOIN "starlink"."starlink_client" AS c ON p.client_id = c.id LEFT JOIN "starlink"."starlink_statut_validation_paiement" AS sv ON p.statut_validation_paiement_id = sv.id WHERE c.code ILIKE \'%CLI-ISP-MBX-00134%\' OR c.code_new ILIKE \'%CLI-ISP-MBX-00134%\' OR p.code_client ILIKE \'%CLI-ISP-MBX-00134%\' ORDER BY p.date_insertion DESC;',
    },
    {
        "question": "Quel est le montant à payer par le client ayant le code CLI-ISP-MBX-00134 ?",
        "sql": 'SELECT c.id, c.code, c.code_new, c.nom, COALESCE((SELECT SUM(f.montant) FROM "starlink"."starlink_facture" AS f WHERE f.client_id = c.id), 0) AS total_facture, COALESCE((SELECT SUM(p.montant) FROM "starlink"."starlink_abonnement_paiement" AS p WHERE p.client_id = c.id), 0) AS total_paye, COALESCE((SELECT SUM(f.montant) FROM "starlink"."starlink_facture" AS f WHERE f.client_id = c.id), 0) - COALESCE((SELECT SUM(p.montant) FROM "starlink"."starlink_abonnement_paiement" AS p WHERE p.client_id = c.id), 0) AS montant_restant_a_payer FROM "starlink"."starlink_client" AS c WHERE c.code ILIKE \'%CLI-ISP-MBX-00134%\' OR c.code_new ILIKE \'%CLI-ISP-MBX-00134%\';',
    },
    {
        "question": "Affiche les détails de la facture numéro FAC-2026-001",
        "sql": 'SELECT f.id, f.num_facture, f.invoice_identifier, COALESCE(c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, f.telephone_client, f.email_client, f.nif, f.montant, f.remise, f.date_insertion, f.date_echeance, fs.description AS statut, ft.description AS type_facture, e.description AS echeance, f.is_integre_obr FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_facture_statut" AS fs ON f.statut_id = fs.id LEFT JOIN "starlink"."starlink_facture_type" AS ft ON f.type_facture_id = ft.id LEFT JOIN "starlink"."starlink_echeance" AS e ON f.echeance_id = e.id WHERE f.num_facture ILIKE \'%FAC-2026-001%\';',
    },
    {
        "question": "Quelles sont les factures échues et non encore payées ?",
        "sql": 'SELECT f.id, f.num_facture, COALESCE(c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, f.montant, f.date_echeance, fs.description AS statut FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_facture_statut" AS fs ON f.statut_id = fs.id WHERE f.date_echeance < CURRENT_DATE AND NOT EXISTS (SELECT 1 FROM "starlink"."starlink_abonnement_paiement" AS p WHERE (p.facture_id = f.id OR p.num_facture = f.num_facture) AND COALESCE(p.montant, 0) > 0) ORDER BY f.date_echeance ASC LIMIT 100;',
    },
    {
        "question": "Quelles sont les factures qui n'ont pas encore été intégrées à l'OBR ?",
        "sql": 'SELECT f.id, f.num_facture, COALESCE(c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, f.montant, f.date_insertion, fs.description AS statut FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_facture_statut" AS fs ON f.statut_id = fs.id WHERE f.is_integre_obr = FALSE OR f.is_integre_obr IS NULL ORDER BY f.date_insertion DESC LIMIT 100;',
    },
    {
        "question": "Affiche les factures qui bénéficient d'une remise",
        "sql": 'SELECT f.id, f.num_facture, COALESCE(c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, f.montant, f.remise, f.date_insertion FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id WHERE f.has_remise = TRUE OR COALESCE(f.remise, 0) > 0 ORDER BY f.date_insertion DESC LIMIT 100;',
    },
    {
        "question": "Quel est le montant total facturé et le montant total payé ?",
        "sql": 'SELECT (SELECT COUNT(*) FROM "starlink"."starlink_facture") AS nombre_factures, (SELECT COALESCE(SUM(montant), 0) FROM "starlink"."starlink_facture") AS total_facture, (SELECT COALESCE(SUM(montant), 0) FROM "starlink"."starlink_abonnement_paiement") AS total_paye, (SELECT COALESCE(SUM(montant), 0) FROM "starlink"."starlink_facture") - (SELECT COALESCE(SUM(montant), 0) FROM "starlink"."starlink_abonnement_paiement") AS total_restant_a_payer;',
    },
    {
        "question": "Combien de factures y a-t-il par statut et quel est leur montant total ?",
        "sql": 'SELECT COALESCE(fs.description, \'Non défini\') AS statut, COUNT(f.id) AS nombre_factures, COALESCE(SUM(f.montant), 0) AS montant_total FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_facture_statut" AS fs ON f.statut_id = fs.id GROUP BY fs.id, fs.description ORDER BY nombre_factures DESC;',
    },
    {
        "question": "Combien de factures y a-t-il par type de facture ?",
        "sql": 'SELECT COALESCE(ft.description, \'Non défini\') AS type_facture, COUNT(f.id) AS nombre_factures, COALESCE(SUM(f.montant), 0) AS montant_total FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_facture_type" AS ft ON f.type_facture_id = ft.id GROUP BY ft.id, ft.description ORDER BY nombre_factures DESC;',
    },
]