EXAMPLES = [
    # --- 1. LISTES GÉNÉRALES & DÉTAILS D'UNE FACTURE ---
    {
        "question": "Affiche les 20 factures les plus récentes",
        "sql": """SELECT f.id, f.num_facture, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, f.montant, f.date_insertion, f.date_echeance, fs.description AS statut, ft.description AS type_facture FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_facture_statut" AS fs ON f.statut_id = fs.id LEFT JOIN "starlink"."starlink_facture_type" AS ft ON f.type_facture_id = ft.id ORDER BY f.date_insertion DESC LIMIT 20;""",
    },
    {
        "question": "Affiche les détails complets de la facture numéro FAC-2026-001",
        "sql": """SELECT f.id, f.num_facture, f.invoice_identifier, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, f.telephone_client, f.email_client, f.nif, f.montant AS montant_facture, COALESCE((SELECT SUM(p.montant) FROM "starlink"."starlink_abonnement_paiement" AS p WHERE p.facture_id = f.id OR p.num_facture ILIKE f.num_facture), 0) AS montant_paye, f.montant - COALESCE((SELECT SUM(p.montant) FROM "starlink"."starlink_abonnement_paiement" AS p WHERE p.facture_id = f.id OR p.num_facture ILIKE f.num_facture), 0) AS reste_a_payer, f.remise, f.date_insertion, f.date_echeance, fs.description AS statut, ft.description AS type_facture, e.description AS echeance, f.is_integre_obr FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_facture_statut" AS fs ON f.statut_id = fs.id LEFT JOIN "starlink"."starlink_facture_type" AS ft ON f.type_facture_id = ft.id LEFT JOIN "starlink"."starlink_echeance" AS e ON f.echeance_id = e.id WHERE f.num_facture ILIKE '%FAC-2026-001%';""",
    },
    {
        "question": "Quel est le montant total à payer et déjà payé pour la facture numéro FN0095-2026-MED ?",
        "sql": """SELECT f.id, f.num_facture, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, COALESCE(f.montant, 0) AS montant_total_facture, COALESCE(SUM(p.montant), 0) AS montant_deja_paye, COALESCE(f.montant, 0) - COALESCE(SUM(p.montant), 0) AS montant_a_payer FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_abonnement_paiement" AS p ON (p.facture_id = f.id OR p.num_facture ILIKE f.num_facture) WHERE f.num_facture ILIKE '%FN0095-2026-MED%' GROUP BY f.id, f.num_facture, c.code_new, c.code, f.code_client, c.nom, f.nom_client, f.montant;""",
    },
    {
        "question": "J'aimerais avoir le montant total payé pour la facture FN0095-2026-MED par UNICEF/GAVI",
        "sql": """SELECT f.id, f.num_facture, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, COALESCE(f.montant, 0) AS montant_facture, COALESCE(SUM(p.montant), 0) AS total_paye, COALESCE(f.montant, 0) - COALESCE(SUM(p.montant), 0) AS reste_a_payer FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_abonnement_paiement" AS p ON (p.facture_id = f.id OR p.num_facture ILIKE f.num_facture) WHERE f.num_facture ILIKE '%FN0095-2026-MED%' GROUP BY f.id, f.num_facture, c.code_new, c.code, f.code_client, c.nom, f.nom_client, f.montant;""",
    },
    {
        "question": "Recherche la facture ayant l'identifiant invoice_identifier INV-2026-998",
        "sql": """SELECT f.id, f.num_facture, f.invoice_identifier, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, f.montant, f.date_insertion, fs.description AS statut FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_facture_statut" AS fs ON f.statut_id = fs.id WHERE f.invoice_identifier ILIKE '%INV-2026-998%';""",
    },
    {
        "question": "Affiche les 50 factures les plus anciennes",
        "sql": """SELECT f.id, f.num_facture, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, f.montant, f.date_insertion, f.date_echeance, fs.description AS statut FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_facture_statut" AS fs ON f.statut_id = fs.id ORDER BY f.date_insertion ASC LIMIT 50;""",
    },
    {
        "question": "Affiche les 20 factures les plus élevées en montant",
        "sql": """SELECT f.id, f.num_facture, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, f.montant, f.date_insertion, fs.description AS statut FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_facture_statut" AS fs ON f.statut_id = fs.id ORDER BY COALESCE(f.montant, 0) DESC LIMIT 20;""",
    },
    {
        "question": "Quelles sont les factures d'un montant supérieur à 1 000 000 ?",
        "sql": """SELECT f.id, f.num_facture, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, f.montant, f.date_insertion, fs.description AS statut FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_facture_statut" AS fs ON f.statut_id = fs.id WHERE COALESCE(f.montant, 0) > 1000000 ORDER BY f.montant DESC LIMIT 100;""",
    },
    {
        "question": "Quelles sont les factures d'un montant compris entre 200 000 et 500 000 ?",
        "sql": """SELECT f.id, f.num_facture, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, f.montant, f.date_insertion, fs.description AS statut FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_facture_statut" AS fs ON f.statut_id = fs.id WHERE COALESCE(f.montant, 0) BETWEEN 200000 AND 500000 ORDER BY f.montant DESC LIMIT 100;""",
    },
    {
        "question": "Affiche toutes les factures avec le montant facturé, le montant payé et le solde restant",
        "sql": """SELECT f.id, f.num_facture, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, COALESCE(f.montant, 0) AS montant_facture, COALESCE(SUM(p.montant), 0) AS montant_paye, COALESCE(f.montant, 0) - COALESCE(SUM(p.montant), 0) AS reste_a_payer, f.date_insertion FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_abonnement_paiement" AS p ON (p.facture_id = f.id OR p.num_facture ILIKE f.num_facture) GROUP BY f.id, f.num_facture, c.code_new, c.code, f.code_client, c.nom, f.nom_client, f.montant, f.date_insertion ORDER BY f.date_insertion DESC LIMIT 100;""",
    },

    # --- 2. FACTURES & PAIEMENTS D'UN CLIENT SPÉCIFIQUE (PAR NOM OU CODE) ---
    {
        "question": "Quelles sont les factures du client CLI-ISP-MBX-00134 ?",
        "sql": """SELECT f.id, f.num_facture, f.montant, COALESCE((SELECT SUM(p.montant) FROM "starlink"."starlink_abonnement_paiement" AS p WHERE p.facture_id = f.id OR p.num_facture ILIKE f.num_facture), 0) AS montant_paye, f.date_insertion, f.date_echeance, fs.description AS statut, ft.description AS type_facture FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_facture_statut" AS fs ON f.statut_id = fs.id LEFT JOIN "starlink"."starlink_facture_type" AS ft ON f.type_facture_id = ft.id WHERE c.code ILIKE '%CLI-ISP-MBX-00134%' OR c.code_new ILIKE '%CLI-ISP-MBX-00134%' OR f.code_client ILIKE '%CLI-ISP-MBX-00134%' ORDER BY f.date_insertion DESC;""",
    },
    {
        "question": "Quelles sont toutes les factures du client UNICEF/GAVI ?",
        "sql": """SELECT f.id, f.num_facture, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, COALESCE(f.montant, 0) AS montant_facture, COALESCE(SUM(p.montant), 0) AS montant_paye, COALESCE(f.montant, 0) - COALESCE(SUM(p.montant), 0) AS reste_a_payer, f.date_insertion, f.date_echeance, fs.description AS statut FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_facture_statut" AS fs ON f.statut_id = fs.id LEFT JOIN "starlink"."starlink_abonnement_paiement" AS p ON (p.facture_id = f.id OR p.num_facture ILIKE f.num_facture) WHERE c.nom ILIKE '%UNICEF/GAVI%' OR f.nom_client ILIKE '%UNICEF/GAVI%' GROUP BY f.id, f.num_facture, c.code_new, c.code, f.code_client, c.nom, f.nom_client, f.montant, f.date_insertion, f.date_echeance, fs.description ORDER BY f.date_insertion DESC;""",
    },
    {
        "question": "Quels sont les paiements effectués par le client CLI-ISP-MBX-00134 ?",
        "sql": """SELECT p.id, COALESCE(c.code_new, c.code, p.code_client) AS code_client, c.nom AS client, p.num_facture, p.montant, p.date_insertion AS date_paiement, p.source, sv.description AS statut_validation FROM "starlink"."starlink_abonnement_paiement" AS p LEFT JOIN "starlink"."starlink_client" AS c ON p.client_id = c.id LEFT JOIN "starlink"."starlink_statut_validation_paiement" AS sv ON p.statut_validation_paiement_id = sv.id WHERE c.code ILIKE '%CLI-ISP-MBX-00134%' OR c.code_new ILIKE '%CLI-ISP-MBX-00134%' OR p.code_client ILIKE '%CLI-ISP-MBX-00134%' ORDER BY p.date_insertion DESC;""",
    },
    {
        "question": "Quels sont tous les paiements effectués par UNICEF/GAVI ?",
        "sql": """SELECT p.id, COALESCE(c.code_new, c.code, p.code_client) AS code_client, c.nom AS client, p.num_facture, p.montant, p.date_insertion AS date_paiement, p.source, sv.description AS statut_validation FROM "starlink"."starlink_abonnement_paiement" AS p LEFT JOIN "starlink"."starlink_client" AS c ON p.client_id = c.id LEFT JOIN "starlink"."starlink_statut_validation_paiement" AS sv ON p.statut_validation_paiement_id = sv.id WHERE c.nom ILIKE '%UNICEF/GAVI%' ORDER BY p.date_insertion DESC;""",
    },
    {
        "question": "Quel est le montant à payer par le client ayant le code CLI-ISP-MBX-00134 ?",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, COALESCE((SELECT SUM(f.montant) FROM "starlink"."starlink_facture" AS f WHERE f.client_id = c.id), 0) AS total_facture, COALESCE((SELECT SUM(p.montant) FROM "starlink"."starlink_abonnement_paiement" AS p WHERE p.client_id = c.id), 0) AS total_paye, COALESCE((SELECT SUM(f.montant) FROM "starlink"."starlink_facture" AS f WHERE f.client_id = c.id), 0) - COALESCE((SELECT SUM(p.montant) FROM "starlink"."starlink_abonnement_paiement" AS p WHERE p.client_id = c.id), 0) AS montant_restant_a_payer FROM "starlink"."starlink_client" AS c WHERE c.code ILIKE '%CLI-ISP-MBX-00134%' OR c.code_new ILIKE '%CLI-ISP-MBX-00134%';""",
    },
    {
        "question": "Quel est le solde global (facturé, payé, restant) du client UNICEF/GAVI ?",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, COALESCE((SELECT SUM(f.montant) FROM "starlink"."starlink_facture" AS f WHERE f.client_id = c.id), 0) AS total_facture, COALESCE((SELECT SUM(p.montant) FROM "starlink"."starlink_abonnement_paiement" AS p WHERE p.client_id = c.id), 0) AS total_paye, COALESCE((SELECT SUM(f.montant) FROM "starlink"."starlink_facture" AS f WHERE f.client_id = c.id), 0) - COALESCE((SELECT SUM(p.montant) FROM "starlink"."starlink_abonnement_paiement" AS p WHERE p.client_id = c.id), 0) AS montant_restant_a_payer FROM "starlink"."starlink_client" AS c WHERE c.nom ILIKE '%UNICEF/GAVI%';""",
    },
    {
        "question": "Combien de factures a reçues le client CLI-ISP-MBX-00134 ?",
        "sql": """SELECT COUNT(f.id) AS nombre_factures, COALESCE(SUM(f.montant), 0) AS montant_total_facture FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id WHERE c.code ILIKE '%CLI-ISP-MBX-00134%' OR c.code_new ILIKE '%CLI-ISP-MBX-00134%' OR f.code_client ILIKE '%CLI-ISP-MBX-00134%';""",
    },
    {
        "question": "Quelles sont les factures impayées du client UNICEF/GAVI ?",
        "sql": """SELECT f.id, f.num_facture, COALESCE(f.montant, 0) AS montant_facture, COALESCE(SUM(p.montant), 0) AS montant_paye, COALESCE(f.montant, 0) - COALESCE(SUM(p.montant), 0) AS reste_a_payer, f.date_insertion, f.date_echeance FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_abonnement_paiement" AS p ON (p.facture_id = f.id OR p.num_facture ILIKE f.num_facture) WHERE c.nom ILIKE '%UNICEF/GAVI%' OR f.nom_client ILIKE '%UNICEF/GAVI%' GROUP BY f.id, f.num_facture, f.montant, f.date_insertion, f.date_echeance HAVING COALESCE(f.montant, 0) - COALESCE(SUM(p.montant), 0) > 0 ORDER BY f.date_echeance ASC;""",
    },
    {
        "question": "Quelle est la dernière facture émise pour le client CLI-ISP-MBX-00134 ?",
        "sql": """SELECT f.id, f.num_facture, f.montant, f.date_insertion, f.date_echeance, fs.description AS statut FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_facture_statut" AS fs ON f.statut_id = fs.id WHERE c.code ILIKE '%CLI-ISP-MBX-00134%' OR c.code_new ILIKE '%CLI-ISP-MBX-00134%' OR f.code_client ILIKE '%CLI-ISP-MBX-00134%' ORDER BY f.date_insertion DESC LIMIT 1;""",
    },
    {
        "question": "Quel est le dernier paiement effectué par le client CLI-ISP-MBX-00134 ?",
        "sql": """SELECT p.id, p.num_facture, p.montant, p.date_insertion AS date_paiement, p.source FROM "starlink"."starlink_abonnement_paiement" AS p LEFT JOIN "starlink"."starlink_client" AS c ON p.client_id = c.id WHERE c.code ILIKE '%CLI-ISP-MBX-00134%' OR c.code_new ILIKE '%CLI-ISP-MBX-00134%' OR p.code_client ILIKE '%CLI-ISP-MBX-00134%' ORDER BY p.date_insertion DESC LIMIT 1;""",
    },

    # --- 3. CLIENTS QUI ONT PAYÉ / QUI N'ONT PAS PAYÉ (SANS MENTION DU MOT FACTURE) ---
    {
        "question": "Fais-moi la liste des clients qui ont déjà payé",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, c.telephone, c.email, COUNT(p.id) AS nombre_paiements, COALESCE(SUM(p.montant), 0) AS total_paye FROM "starlink"."starlink_client" AS c JOIN "starlink"."starlink_abonnement_paiement" AS p ON p.client_id = c.id WHERE COALESCE(p.montant, 0) > 0 GROUP BY c.id, c.code, c.code_new, c.nom, c.telephone, c.email ORDER BY total_paye DESC;""",
    },
    {
        "question": "Fais-moi la liste des clients qui n'ont pas encore payé",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, c.telephone, c.email FROM "starlink"."starlink_client" AS c WHERE NOT EXISTS (SELECT 1 FROM "starlink"."starlink_abonnement_paiement" AS p WHERE p.client_id = c.id AND COALESCE(p.montant, 0) > 0) ORDER BY c.nom;""",
    },
    {
        "question": "Quels clients ont des factures mais n'ont encore effectué aucun paiement ?",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, c.telephone, c.email, COUNT(f.id) AS nombre_factures, COALESCE(SUM(f.montant), 0) AS total_du FROM "starlink"."starlink_client" AS c JOIN "starlink"."starlink_facture" AS f ON f.client_id = c.id WHERE NOT EXISTS (SELECT 1 FROM "starlink"."starlink_abonnement_paiement" AS p WHERE p.client_id = c.id AND COALESCE(p.montant, 0) > 0) GROUP BY c.id, c.code, c.code_new, c.nom, c.telephone, c.email ORDER BY total_du DESC;""",
    },
    {
        "question": "Quels clients ont un solde impayé ou un reste à payer ?",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, c.telephone, c.email, COALESCE(f_tot.total_facture, 0) AS total_facture, COALESCE(p_tot.total_paye, 0) AS total_paye, COALESCE(f_tot.total_facture, 0) - COALESCE(p_tot.total_paye, 0) AS reste_a_payer FROM "starlink"."starlink_client" AS c LEFT JOIN (SELECT client_id, SUM(montant) AS total_facture FROM "starlink"."starlink_facture" GROUP BY client_id) AS f_tot ON f_tot.client_id = c.id LEFT JOIN (SELECT client_id, SUM(montant) AS total_paye FROM "starlink"."starlink_abonnement_paiement" GROUP BY client_id) AS p_tot ON p_tot.client_id = c.id WHERE COALESCE(f_tot.total_facture, 0) - COALESCE(p_tot.total_paye, 0) > 0 ORDER BY reste_a_payer DESC;""",
    },
    {
        "question": "Quels clients sont totalement à jour dans leurs paiements ?",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, c.telephone, c.email, COALESCE(f_tot.total_facture, 0) AS total_facture, COALESCE(p_tot.total_paye, 0) AS total_paye FROM "starlink"."starlink_client" AS c JOIN (SELECT client_id, SUM(montant) AS total_facture FROM "starlink"."starlink_facture" GROUP BY client_id) AS f_tot ON f_tot.client_id = c.id LEFT JOIN (SELECT client_id, SUM(montant) AS total_paye FROM "starlink"."starlink_abonnement_paiement" GROUP BY client_id) AS p_tot ON p_tot.client_id = c.id WHERE COALESCE(f_tot.total_facture, 0) > 0 AND COALESCE(p_tot.total_paye, 0) >= COALESCE(f_tot.total_facture, 0) ORDER BY c.nom;""",
    },
    {
        "question": "Quels clients ont payé partiellement leurs factures ?",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, c.telephone, COALESCE(f_tot.total_facture, 0) AS total_facture, COALESCE(p_tot.total_paye, 0) AS total_paye, COALESCE(f_tot.total_facture, 0) - COALESCE(p_tot.total_paye, 0) AS reste_a_payer FROM "starlink"."starlink_client" AS c JOIN (SELECT client_id, SUM(montant) AS total_facture FROM "starlink"."starlink_facture" GROUP BY client_id) AS f_tot ON f_tot.client_id = c.id JOIN (SELECT client_id, SUM(montant) AS total_paye FROM "starlink"."starlink_abonnement_paiement" GROUP BY client_id) AS p_tot ON p_tot.client_id = c.id WHERE COALESCE(p_tot.total_paye, 0) > 0 AND COALESCE(p_tot.total_paye, 0) < COALESCE(f_tot.total_facture, 0) ORDER BY reste_a_payer DESC;""",
    },
    {
        "question": "Quels sont les 10 meilleurs clients payeurs ?",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, c.telephone, COUNT(p.id) AS nombre_paiements, COALESCE(SUM(p.montant), 0) AS total_paye FROM "starlink"."starlink_client" AS c JOIN "starlink"."starlink_abonnement_paiement" AS p ON p.client_id = c.id WHERE COALESCE(p.montant, 0) > 0 GROUP BY c.id, c.code, c.code_new, c.nom, c.telephone ORDER BY total_paye DESC LIMIT 10;""",
    },
    {
        "question": "Quels sont les 10 plus gros débiteurs ou clients avec le plus grand impayé ?",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, c.telephone, COALESCE(f_tot.total_facture, 0) AS total_facture, COALESCE(p_tot.total_paye, 0) AS total_paye, COALESCE(f_tot.total_facture, 0) - COALESCE(p_tot.total_paye, 0) AS dette_restante FROM "starlink"."starlink_client" AS c LEFT JOIN (SELECT client_id, SUM(montant) AS total_facture FROM "starlink"."starlink_facture" GROUP BY client_id) AS f_tot ON f_tot.client_id = c.id LEFT JOIN (SELECT client_id, SUM(montant) AS total_paye FROM "starlink"."starlink_abonnement_paiement" GROUP BY client_id) AS p_tot ON p_tot.client_id = c.id WHERE COALESCE(f_tot.total_facture, 0) - COALESCE(p_tot.total_paye, 0) > 0 ORDER BY dette_restante DESC LIMIT 10;""",
    },
    {
        "question": "Combien de clients distincts ont effectué au moins un paiement ?",
        "sql": """SELECT COUNT(DISTINCT client_id) AS nombre_clients_payeurs FROM "starlink"."starlink_abonnement_paiement" WHERE COALESCE(montant, 0) > 0;""",
    },
    {
        "question": "Combien de clients n'ont encore jamais payé ?",
        "sql": """SELECT COUNT(*) AS nombre_clients_sans_paiement FROM "starlink"."starlink_client" AS c WHERE NOT EXISTS (SELECT 1 FROM "starlink"."starlink_abonnement_paiement" AS p WHERE p.client_id = c.id AND COALESCE(p.montant, 0) > 0);""",
    },

    # --- 4. FACTURES PAYÉES, IMPAYÉES, PARTIELLES & ÉCHUES ---
    {
        "question": "Liste les factures dont le paiement n'est pas encore enregistré",
        "sql": """SELECT f.id, f.num_facture, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, f.montant, f.date_insertion, f.date_echeance, fs.description AS statut FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_facture_statut" AS fs ON f.statut_id = fs.id WHERE NOT EXISTS (SELECT 1 FROM "starlink"."starlink_abonnement_paiement" AS p WHERE (p.facture_id = f.id OR p.num_facture ILIKE f.num_facture) AND COALESCE(p.montant, 0) > 0) ORDER BY f.date_echeance ASC LIMIT 100;""",
    },
    {
        "question": "Quelles sont les factures entièrement payées ?",
        "sql": """SELECT f.id, f.num_facture, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, COALESCE(f.montant, 0) AS montant_facture, COALESCE(SUM(p.montant), 0) AS montant_paye, f.date_insertion FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_abonnement_paiement" AS p ON (p.facture_id = f.id OR p.num_facture ILIKE f.num_facture) GROUP BY f.id, f.num_facture, c.code_new, c.code, f.code_client, c.nom, f.nom_client, f.montant, f.date_insertion HAVING COALESCE(f.montant, 0) > 0 AND COALESCE(SUM(p.montant), 0) >= COALESCE(f.montant, 0) ORDER BY f.date_insertion DESC LIMIT 100;""",
    },
    {
        "question": "Quelles sont les factures partiellement payées ?",
        "sql": """SELECT f.id, f.num_facture, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, COALESCE(f.montant, 0) AS montant_facture, COALESCE(SUM(p.montant), 0) AS montant_paye, COALESCE(f.montant, 0) - COALESCE(SUM(p.montant), 0) AS reste_a_payer, f.date_echeance FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_abonnement_paiement" AS p ON (p.facture_id = f.id OR p.num_facture ILIKE f.num_facture) GROUP BY f.id, f.num_facture, c.code_new, c.code, f.code_client, c.nom, f.nom_client, f.montant, f.date_echeance HAVING COALESCE(SUM(p.montant), 0) > 0 AND COALESCE(SUM(p.montant), 0) < COALESCE(f.montant, 0) ORDER BY reste_a_payer DESC LIMIT 100;""",
    },
    {
        "question": "Quelles sont les factures échues et non encore payées ?",
        "sql": """SELECT f.id, f.num_facture, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, f.montant, f.date_echeance, CURRENT_DATE - f.date_echeance::date AS jours_retard, fs.description AS statut FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_facture_statut" AS fs ON f.statut_id = fs.id WHERE f.date_echeance < CURRENT_DATE AND NOT EXISTS (SELECT 1 FROM "starlink"."starlink_abonnement_paiement" AS p WHERE (p.facture_id = f.id OR p.num_facture ILIKE f.num_facture) AND COALESCE(p.montant, 0) > 0) ORDER BY f.date_echeance ASC LIMIT 100;""",
    },
    {
        "question": "Quelles sont les factures qui arrivent à échéance cette semaine ?",
        "sql": """SELECT f.id, f.num_facture, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, f.montant, f.date_echeance, fs.description AS statut FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_facture_statut" AS fs ON f.statut_id = fs.id WHERE f.date_echeance BETWEEN CURRENT_DATE AND CURRENT_DATE + INTERVAL '7 days' ORDER BY f.date_echeance ASC;""",
    },
    {
        "question": "Quelles sont les factures échues depuis plus de 30 jours et impayées ?",
        "sql": """SELECT f.id, f.num_facture, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, f.montant, f.date_echeance, CURRENT_DATE - f.date_echeance::date AS jours_retard FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id WHERE f.date_echeance < CURRENT_DATE - INTERVAL '30 days' AND NOT EXISTS (SELECT 1 FROM "starlink"."starlink_abonnement_paiement" AS p WHERE (p.facture_id = f.id OR p.num_facture ILIKE f.num_facture) AND COALESCE(p.montant, 0) > 0) ORDER BY f.date_echeance ASC LIMIT 100;""",
    },
    {
        "question": "Quelles sont les factures non échues et non encore payées ?",
        "sql": """SELECT f.id, f.num_facture, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, f.montant, f.date_echeance FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id WHERE f.date_echeance >= CURRENT_DATE AND NOT EXISTS (SELECT 1 FROM "starlink"."starlink_abonnement_paiement" AS p WHERE (p.facture_id = f.id OR p.num_facture ILIKE f.num_facture) AND COALESCE(p.montant, 0) > 0) ORDER BY f.date_echeance ASC LIMIT 100;""",
    },
    {
        "question": "Combien de factures sont impayées au total et pour quel montant ?",
        "sql": """SELECT COUNT(*) AS nombre_factures_impayees, COALESCE(SUM(f.montant), 0) AS montant_total_impaye FROM "starlink"."starlink_facture" AS f WHERE NOT EXISTS (SELECT 1 FROM "starlink"."starlink_abonnement_paiement" AS p WHERE (p.facture_id = f.id OR p.num_facture ILIKE f.num_facture) AND COALESCE(p.montant, 0) > 0);""",
    },
    {
        "question": "Combien de factures sont échues et impayées ?",
        "sql": """SELECT COUNT(*) AS nombre_factures_echues, COALESCE(SUM(f.montant), 0) AS montant_total_echu FROM "starlink"."starlink_facture" AS f WHERE f.date_echeance < CURRENT_DATE AND NOT EXISTS (SELECT 1 FROM "starlink"."starlink_abonnement_paiement" AS p WHERE (p.facture_id = f.id OR p.num_facture ILIKE f.num_facture) AND COALESCE(p.montant, 0) > 0);""",
    },
    {
        "question": "Affiche les factures avec un trop-perçu (montant payé supérieur au montant facturé)",
        "sql": """SELECT f.id, f.num_facture, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, COALESCE(f.montant, 0) AS montant_facture, COALESCE(SUM(p.montant), 0) AS montant_paye, COALESCE(SUM(p.montant), 0) - COALESCE(f.montant, 0) AS trop_percu FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_abonnement_paiement" AS p ON (p.facture_id = f.id OR p.num_facture ILIKE f.num_facture) GROUP BY f.id, f.num_facture, c.code_new, c.code, f.code_client, c.nom, f.nom_client, f.montant HAVING COALESCE(SUM(p.montant), 0) > COALESCE(f.montant, 0) ORDER BY trop_percu DESC;""",
    },

    # --- 5. PAIEMENTS DÉTAILLÉS, SOURCES & VALIDATION ---
    {
        "question": "Affiche les 30 derniers paiements enregistrés",
        "sql": """SELECT p.id, COALESCE(c.code_new, c.code, p.code_client) AS code_client, c.nom AS client, p.num_facture, p.montant, p.date_insertion AS date_paiement, p.source, sv.description AS statut_validation FROM "starlink"."starlink_abonnement_paiement" AS p LEFT JOIN "starlink"."starlink_client" AS c ON p.client_id = c.id LEFT JOIN "starlink"."starlink_statut_validation_paiement" AS sv ON p.statut_validation_paiement_id = sv.id ORDER BY p.date_insertion DESC LIMIT 30;""",
    },
    {
        "question": "Quels sont les paiements associés à la facture FN0095-2026-MED ?",
        "sql": """SELECT p.id, COALESCE(c.code_new, c.code, p.code_client) AS code_client, c.nom AS client, p.num_facture, p.montant, p.date_insertion AS date_paiement, p.source, sv.description AS statut_validation FROM "starlink"."starlink_abonnement_paiement" AS p LEFT JOIN "starlink"."starlink_client" AS c ON p.client_id = c.id LEFT JOIN "starlink"."starlink_facture" AS f ON p.facture_id = f.id LEFT JOIN "starlink"."starlink_statut_validation_paiement" AS sv ON p.statut_validation_paiement_id = sv.id WHERE p.num_facture ILIKE '%FN0095-2026-MED%' OR f.num_facture ILIKE '%FN0095-2026-MED%' ORDER BY p.date_insertion DESC;""",
    },
    {
        "question": "Quels sont les statuts de validation des paiements disponibles ?",
        "sql": """SELECT id, description FROM "starlink"."starlink_statut_validation_paiement" ORDER BY description;""",
    },
    {
        "question": "Combien de paiements avons-nous par statut de validation ?",
        "sql": """SELECT COALESCE(sv.description, 'Non défini') AS statut_validation, COUNT(p.id) AS nombre_paiements, COALESCE(SUM(p.montant), 0) AS montant_total FROM "starlink"."starlink_abonnement_paiement" AS p LEFT JOIN "starlink"."starlink_statut_validation_paiement" AS sv ON p.statut_validation_paiement_id = sv.id GROUP BY sv.id, sv.description ORDER BY montant_total DESC;""",
    },
    {
        "question": "Quels sont les paiements en attente de validation ?",
        "sql": """SELECT p.id, COALESCE(c.code_new, c.code, p.code_client) AS code_client, c.nom AS client, p.num_facture, p.montant, p.date_insertion AS date_paiement, p.source, sv.description AS statut_validation FROM "starlink"."starlink_abonnement_paiement" AS p LEFT JOIN "starlink"."starlink_client" AS c ON p.client_id = c.id LEFT JOIN "starlink"."starlink_statut_validation_paiement" AS sv ON p.statut_validation_paiement_id = sv.id WHERE sv.description ILIKE '%Attente%' OR p.statut_validation_paiement_id IS NULL ORDER BY p.date_insertion DESC LIMIT 100;""",
    },
    {
        "question": "Quels sont les paiements déjà validés ?",
        "sql": """SELECT p.id, COALESCE(c.code_new, c.code, p.code_client) AS code_client, c.nom AS client, p.num_facture, p.montant, p.date_insertion AS date_paiement, p.source, sv.description AS statut_validation FROM "starlink"."starlink_abonnement_paiement" AS p LEFT JOIN "starlink"."starlink_client" AS c ON p.client_id = c.id LEFT JOIN "starlink"."starlink_statut_validation_paiement" AS sv ON p.statut_validation_paiement_id = sv.id WHERE sv.description ILIKE '%Valid%' ORDER BY p.date_insertion DESC LIMIT 100;""",
    },
    {
        "question": "Quels sont les paiements rejetés ou annulés ?",
        "sql": """SELECT p.id, COALESCE(c.code_new, c.code, p.code_client) AS code_client, c.nom AS client, p.num_facture, p.montant, p.date_insertion AS date_paiement, p.source, sv.description AS statut_validation FROM "starlink"."starlink_abonnement_paiement" AS p LEFT JOIN "starlink"."starlink_client" AS c ON p.client_id = c.id LEFT JOIN "starlink"."starlink_statut_validation_paiement" AS sv ON p.statut_validation_paiement_id = sv.id WHERE sv.description ILIKE '%Rejet%' OR sv.description ILIKE '%Annul%' ORDER BY p.date_insertion DESC LIMIT 100;""",
    },
    {
        "question": "Répartition des paiements par source ou mode de paiement",
        "sql": """SELECT COALESCE(NULLIF(TRIM(source), ''), 'Non spécifiée') AS source_paiement, COUNT(*) AS nombre_paiements, COALESCE(SUM(montant), 0) AS montant_total FROM "starlink"."starlink_abonnement_paiement" GROUP BY COALESCE(NULLIF(TRIM(source), ''), 'Non spécifiée') ORDER BY montant_total DESC;""",
    },
    {
        "question": "Quels sont les paiements qui ne sont rattachés à aucune facture ?",
        "sql": """SELECT p.id, COALESCE(c.code_new, c.code, p.code_client) AS code_client, c.nom AS client, p.num_facture, p.montant, p.date_insertion AS date_paiement, p.source FROM "starlink"."starlink_abonnement_paiement" AS p LEFT JOIN "starlink"."starlink_client" AS c ON p.client_id = c.id WHERE p.facture_id IS NULL AND (p.num_facture IS NULL OR TRIM(p.num_facture) = '') ORDER BY p.date_insertion DESC LIMIT 100;""",
    },
    {
        "question": "Quels sont les 15 plus gros paiements individuels enregistrés ?",
        "sql": """SELECT p.id, COALESCE(c.code_new, c.code, p.code_client) AS code_client, c.nom AS client, p.num_facture, p.montant, p.date_insertion AS date_paiement, p.source FROM "starlink"."starlink_abonnement_paiement" AS p LEFT JOIN "starlink"."starlink_client" AS c ON p.client_id = c.id ORDER BY COALESCE(p.montant, 0) DESC LIMIT 15;""",
    },

    # --- 6. ANALYSES TEMPORELLES (AUJOURD'HUI, CE MOIS, CETTE ANNÉE, PAR MOIS) ---
    {
        "question": "Quelles sont les factures émises aujourd'hui ?",
        "sql": """SELECT f.id, f.num_facture, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, f.montant, f.date_insertion, fs.description AS statut FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_facture_statut" AS fs ON f.statut_id = fs.id WHERE f.date_insertion::date = CURRENT_DATE ORDER BY f.date_insertion DESC;""",
    },
    {
        "question": "Quels sont les paiements reçus aujourd'hui ?",
        "sql": """SELECT p.id, COALESCE(c.code_new, c.code, p.code_client) AS code_client, c.nom AS client, p.num_facture, p.montant, p.date_insertion, p.source FROM "starlink"."starlink_abonnement_paiement" AS p LEFT JOIN "starlink"."starlink_client" AS c ON p.client_id = c.id WHERE p.date_insertion::date = CURRENT_DATE ORDER BY p.date_insertion DESC;""",
    },
    {
        "question": "Quel est le montant total facturé et payé ce mois-ci ?",
        "sql": """SELECT (SELECT COUNT(*) FROM "starlink"."starlink_facture" WHERE DATE_TRUNC('month', date_insertion) = DATE_TRUNC('month', CURRENT_DATE)) AS factures_du_mois, (SELECT COALESCE(SUM(montant), 0) FROM "starlink"."starlink_facture" WHERE DATE_TRUNC('month', date_insertion) = DATE_TRUNC('month', CURRENT_DATE)) AS total_facture_mois, (SELECT COUNT(*) FROM "starlink"."starlink_abonnement_paiement" WHERE DATE_TRUNC('month', date_insertion) = DATE_TRUNC('month', CURRENT_DATE)) AS paiements_du_mois, (SELECT COALESCE(SUM(montant), 0) FROM "starlink"."starlink_abonnement_paiement" WHERE DATE_TRUNC('month', date_insertion) = DATE_TRUNC('month', CURRENT_DATE)) AS total_paye_mois;""",
    },
    {
        "question": "Quel est le montant total facturé et payé le mois dernier ?",
        "sql": """SELECT (SELECT COUNT(*) FROM "starlink"."starlink_facture" WHERE DATE_TRUNC('month', date_insertion) = DATE_TRUNC('month', CURRENT_DATE - INTERVAL '1 month')) AS factures_mois_dernier, (SELECT COALESCE(SUM(montant), 0) FROM "starlink"."starlink_facture" WHERE DATE_TRUNC('month', date_insertion) = DATE_TRUNC('month', CURRENT_DATE - INTERVAL '1 month')) AS total_facture_mois_dernier, (SELECT COALESCE(SUM(montant), 0) FROM "starlink"."starlink_abonnement_paiement" WHERE DATE_TRUNC('month', date_insertion) = DATE_TRUNC('month', CURRENT_DATE - INTERVAL '1 month')) AS total_paye_mois_dernier;""",
    },
    {
        "question": "Quelles sont les factures émises cette année ?",
        "sql": """SELECT f.id, f.num_facture, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, f.montant, f.date_insertion, fs.description AS statut FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_facture_statut" AS fs ON f.statut_id = fs.id WHERE EXTRACT(YEAR FROM f.date_insertion) = EXTRACT(YEAR FROM CURRENT_DATE) ORDER BY f.date_insertion DESC LIMIT 100;""",
    },
    {
        "question": "Évolution mensuelle du chiffre d'affaires facturé sur les 12 derniers mois",
        "sql": """SELECT TO_CHAR(DATE_TRUNC('month', date_insertion), 'YYYY-MM') AS mois, COUNT(*) AS nombre_factures, COALESCE(SUM(montant), 0) AS montant_facture FROM "starlink"."starlink_facture" WHERE date_insertion >= DATE_TRUNC('month', CURRENT_DATE) - INTERVAL '11 months' GROUP BY DATE_TRUNC('month', date_insertion) ORDER BY DATE_TRUNC('month', date_insertion) ASC;""",
    },
    {
        "question": "Évolution mensuelle des paiements encaissés sur les 12 derniers mois",
        "sql": """SELECT TO_CHAR(DATE_TRUNC('month', date_insertion), 'YYYY-MM') AS mois, COUNT(*) AS nombre_paiements, COALESCE(SUM(montant), 0) AS montant_encaisse FROM "starlink"."starlink_abonnement_paiement" WHERE date_insertion >= DATE_TRUNC('month', CURRENT_DATE) - INTERVAL '11 months' GROUP BY DATE_TRUNC('month', date_insertion) ORDER BY DATE_TRUNC('month', date_insertion) ASC;""",
    },
    {
        "question": "Compare le montant facturé et le montant encaissé par mois cette année",
        "sql": """WITH f_m AS (SELECT DATE_TRUNC('month', date_insertion) AS mois, SUM(montant) AS facture FROM "starlink"."starlink_facture" WHERE EXTRACT(YEAR FROM date_insertion) = EXTRACT(YEAR FROM CURRENT_DATE) GROUP BY 1), p_m AS (SELECT DATE_TRUNC('month', date_insertion) AS mois, SUM(montant) AS paye FROM "starlink"."starlink_abonnement_paiement" WHERE EXTRACT(YEAR FROM date_insertion) = EXTRACT(YEAR FROM CURRENT_DATE) GROUP BY 1) SELECT TO_CHAR(COALESCE(f_m.mois, p_m.mois), 'YYYY-MM') AS mois, COALESCE(f_m.facture, 0) AS total_facture, COALESCE(p_m.paye, 0) AS total_paye, COALESCE(f_m.facture, 0) - COALESCE(p_m.paye, 0) AS ecart FROM f_m FULL OUTER JOIN p_m ON f_m.mois = p_m.mois ORDER BY mois ASC;""",
    },
    {
        "question": "Quels sont les paiements effectués en novembre 2026 ?",
        "sql": """SELECT p.id, COALESCE(c.code_new, c.code, p.code_client) AS code_client, c.nom AS client, p.num_facture, p.montant, p.date_insertion, p.source FROM "starlink"."starlink_abonnement_paiement" AS p LEFT JOIN "starlink"."starlink_client" AS c ON p.client_id = c.id WHERE p.date_insertion >= '2026-11-01' AND p.date_insertion < '2026-12-01' ORDER BY p.date_insertion DESC;""",
    },
    {
        "question": "Quelles sont les factures émises en octobre 2026 ?",
        "sql": """SELECT f.id, f.num_facture, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, f.montant, f.date_insertion, fs.description AS statut FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_facture_statut" AS fs ON f.statut_id = fs.id WHERE f.date_insertion >= '2026-10-01' AND f.date_insertion < '2026-11-01' ORDER BY f.date_insertion DESC;""",
    },

    # --- 7. OBR, REMISES, STATUTS, TYPES DE FACTURES & ÉCHÉANCES ---
    {
        "question": "Quelles sont les factures qui n'ont pas encore été intégrées à l'OBR ?",
        "sql": """SELECT f.id, f.num_facture, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, f.montant, f.date_insertion, fs.description AS statut FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_facture_statut" AS fs ON f.statut_id = fs.id WHERE f.is_integre_obr = FALSE OR f.is_integre_obr IS NULL ORDER BY f.date_insertion DESC LIMIT 100;""",
    },
    {
        "question": "Quelles sont les factures déjà intégrées à l'OBR ?",
        "sql": """SELECT f.id, f.num_facture, f.invoice_identifier, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, f.montant, f.date_insertion FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id WHERE f.is_integre_obr = TRUE ORDER BY f.date_insertion DESC LIMIT 100;""",
    },
    {
        "question": "Combien de factures sont intégrées à l'OBR vs non intégrées ?",
        "sql": """SELECT CASE WHEN is_integre_obr = TRUE THEN 'Intégrée OBR' ELSE 'Non intégrée OBR' END AS statut_obr, COUNT(*) AS nombre_factures, COALESCE(SUM(montant), 0) AS montant_total FROM "starlink"."starlink_facture" GROUP BY is_integre_obr ORDER BY nombre_factures DESC;""",
    },
    {
        "question": "Affiche les factures qui bénéficient d'une remise",
        "sql": """SELECT f.id, f.num_facture, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, f.montant, f.remise, f.date_insertion FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id WHERE f.has_remise = TRUE OR COALESCE(f.remise, 0) > 0 ORDER BY f.remise DESC, f.date_insertion DESC LIMIT 100;""",
    },
    {
        "question": "Quel est le montant total des remises accordées sur l'ensemble des factures ?",
        "sql": """SELECT COUNT(*) FILTER (WHERE has_remise = TRUE OR COALESCE(remise, 0) > 0) AS nombre_factures_avec_remise, COALESCE(SUM(remise), 0) AS total_remises_accordees FROM "starlink"."starlink_facture";""",
    },
    {
        "question": "Combien de factures y a-t-il par statut et quel est leur montant total ?",
        "sql": """SELECT COALESCE(fs.description, 'Non défini') AS statut, COUNT(f.id) AS nombre_factures, COALESCE(SUM(f.montant), 0) AS montant_total FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_facture_statut" AS fs ON f.statut_id = fs.id GROUP BY fs.id, fs.description ORDER BY nombre_factures DESC;""",
    },
    {
        "question": "Combien de factures y a-t-il par type de facture ?",
        "sql": """SELECT COALESCE(ft.description, 'Non défini') AS type_facture, COUNT(f.id) AS nombre_factures, COALESCE(SUM(f.montant), 0) AS montant_total FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_facture_type" AS ft ON f.type_facture_id = ft.id GROUP BY ft.id, ft.description ORDER BY nombre_factures DESC;""",
    },
    {
        "question": "Quelles sont toutes les factures de type proforma ?",
        "sql": """SELECT f.id, f.num_facture, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, f.montant, f.date_insertion, fs.description AS statut FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_facture_statut" AS fs ON f.statut_id = fs.id LEFT JOIN "starlink"."starlink_facture_type" AS ft ON f.type_facture_id = ft.id WHERE ft.description ILIKE '%Proforma%' ORDER BY f.date_insertion DESC LIMIT 100;""",
    },
    {
        "question": "Quelles sont toutes les factures de type abonnement mensuel ou récurrent ?",
        "sql": """SELECT f.id, f.num_facture, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, f.montant, f.date_insertion, fs.description AS statut FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_facture_statut" AS fs ON f.statut_id = fs.id LEFT JOIN "starlink"."starlink_facture_type" AS ft ON f.type_facture_id = ft.id WHERE ft.description ILIKE '%Abonnement%' OR ft.description ILIKE '%Mensuel%' ORDER BY f.date_insertion DESC LIMIT 100;""",
    },
    {
        "question": "Quelles sont toutes les factures de type équipement ou kit ?",
        "sql": """SELECT f.id, f.num_facture, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, f.montant, f.date_insertion, fs.description AS statut FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_facture_statut" AS fs ON f.statut_id = fs.id LEFT JOIN "starlink"."starlink_facture_type" AS ft ON f.type_facture_id = ft.id WHERE ft.description ILIKE '%Equipement%' OR ft.description ILIKE '%Équipement%' OR ft.description ILIKE '%Kit%' ORDER BY f.date_insertion DESC LIMIT 100;""",
    },
    {
        "question": "Répartition des factures par modalité d'échéance",
        "sql": """SELECT COALESCE(e.description, 'Non définie') AS echeance, COUNT(f.id) AS nombre_factures, COALESCE(SUM(f.montant), 0) AS montant_total FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_echeance" AS e ON f.echeance_id = e.id GROUP BY e.id, e.description ORDER BY nombre_factures DESC;""",
    },
    {
        "question": "Quelles sont les factures annulées ?",
        "sql": """SELECT f.id, f.num_facture, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, f.montant, f.date_insertion, fs.description AS statut FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id LEFT JOIN "starlink"."starlink_facture_statut" AS fs ON f.statut_id = fs.id WHERE fs.description ILIKE '%Annul%' ORDER BY f.date_insertion DESC LIMIT 100;""",
    },

    # --- 8. BILANS FINANCIERS GLOBAUX & TAUX DE RECOUVREMENT ---
    {
        "question": "Quel est le montant total facturé et le montant total payé ?",
        "sql": """SELECT (SELECT COUNT(*) FROM "starlink"."starlink_facture") AS nombre_factures, (SELECT COALESCE(SUM(montant), 0) FROM "starlink"."starlink_facture") AS total_facture, (SELECT COALESCE(SUM(montant), 0) FROM "starlink"."starlink_abonnement_paiement") AS total_paye, (SELECT COALESCE(SUM(montant), 0) FROM "starlink"."starlink_facture") - (SELECT COALESCE(SUM(montant), 0) FROM "starlink"."starlink_abonnement_paiement") AS total_restant_a_payer;""",
    },
    {
        "question": "Quel est le taux global de recouvrement des factures ?",
        "sql": """WITH totaux AS (SELECT (SELECT COALESCE(SUM(montant), 0) FROM "starlink"."starlink_facture") AS total_facture, (SELECT COALESCE(SUM(montant), 0) FROM "starlink"."starlink_abonnement_paiement") AS total_paye) SELECT total_facture, total_paye, total_facture - total_paye AS reste_a_recouvrer, ROUND(100.0 * total_paye / NULLIF(total_facture, 0), 2) AS taux_recouvrement_pourcent FROM totaux;""",
    },
    {
        "question": "Quel est le montant moyen d'une facture ?",
        "sql": """SELECT COUNT(*) AS nombre_factures, ROUND(AVG(COALESCE(montant, 0)), 2) AS montant_moyen_facture, MIN(montant) AS montant_minimum, MAX(montant) AS montant_maximum FROM "starlink"."starlink_facture";""",
    },
    {
        "question": "Quel est le montant moyen d'un paiement ?",
        "sql": """SELECT COUNT(*) AS nombre_paiements, ROUND(AVG(COALESCE(montant, 0)), 2) AS montant_moyen_paiement, MIN(montant) AS montant_minimum, MAX(montant) AS montant_maximum FROM "starlink"."starlink_abonnement_paiement";""",
    },
    {
        "question": "Quelles sont les factures sans client associé en base ?",
        "sql": """SELECT f.id, f.num_facture, f.code_client, f.nom_client, f.montant, f.date_insertion FROM "starlink"."starlink_facture" AS f WHERE f.client_id IS NULL ORDER BY f.date_insertion DESC LIMIT 100;""",
    },
    {
        "question": "Quelles sont les factures sans date d'échéance définie ?",
        "sql": """SELECT f.id, f.num_facture, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, f.montant, f.date_insertion FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id WHERE f.date_echeance IS NULL ORDER BY f.date_insertion DESC LIMIT 100;""",
    },
    {
        "question": "Quels clients ont généré le plus de chiffre d'affaires facturé ?",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, COUNT(f.id) AS nombre_factures, COALESCE(SUM(f.montant), 0) AS chiffre_affaires_facture FROM "starlink"."starlink_client" AS c JOIN "starlink"."starlink_facture" AS f ON f.client_id = c.id GROUP BY c.id, c.code, c.code_new, c.nom ORDER BY chiffre_affaires_facture DESC LIMIT 15;""",
    },
    {
        "question": "Quelles factures ont reçu plusieurs paiements échelonnés ?",
        "sql": """SELECT f.id, f.num_facture, COALESCE(c.code_new, c.code, f.code_client) AS code_client, COALESCE(c.nom, f.nom_client) AS client, f.montant AS montant_facture, COUNT(p.id) AS nombre_paiements, COALESCE(SUM(p.montant), 0) AS total_paye FROM "starlink"."starlink_facture" AS f LEFT JOIN "starlink"."starlink_client" AS c ON f.client_id = c.id JOIN "starlink"."starlink_abonnement_paiement" AS p ON (p.facture_id = f.id OR p.num_facture ILIKE f.num_facture) GROUP BY f.id, f.num_facture, c.code_new, c.code, f.code_client, c.nom, f.nom_client, f.montant HAVING COUNT(p.id) > 1 ORDER BY nombre_paiements DESC, total_paye DESC LIMIT 100;""",
    },
    {
        "question": "Quels sont tous les statuts de facture existants ?",
        "sql": """SELECT id, description FROM "starlink"."starlink_facture_statut" ORDER BY description;""",
    },
    {
        "question": "Quels sont tous les types de facture existants ?",
        "sql": """SELECT id, description FROM "starlink"."starlink_facture_type" ORDER BY description;""",
    },
    {
        "question": "Quelles sont toutes les échéances de facture existantes ?",
        "sql": """SELECT id, description FROM "starlink"."starlink_echeance" ORDER BY description;""",
    },
]
