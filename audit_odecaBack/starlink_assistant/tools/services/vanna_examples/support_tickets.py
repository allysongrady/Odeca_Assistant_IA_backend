EXAMPLES = [
    {
        "question": "Affiche les demandes de support les plus recentes",
        "sql": 'SELECT r.id, COALESCE(c.code, r.code_client) AS code_client, c.nom AS client, c.telephone, r.date_contact, r.date_insertion, s.description AS statut FROM "starlink"."starlink_support_client_request" AS r LEFT JOIN "starlink"."starlink_client" AS c ON r.client_id = c.id LEFT JOIN "starlink"."starlink_support_status" AS s ON s.statut_id = r.statut ORDER BY r.date_insertion DESC LIMIT 100;',
    },
    {
        "question": "Quels tickets de support Starlink sont encore à traiter ?",
        "sql": 'SELECT r.id, COALESCE(c.code, r.code_client) AS code_client, c.nom AS client, c.telephone, r.date_contact, r.date_insertion, s.description AS statut FROM "starlink"."starlink_support_client_request" AS r LEFT JOIN "starlink"."starlink_client" AS c ON r.client_id = c.id JOIN "starlink"."starlink_support_status" AS s ON s.statut_id = r.statut WHERE s.description ILIKE \'%attente%\' ORDER BY r.date_insertion DESC LIMIT 100;',
    },
    {
        "question": "Quelles sont les demandes de support du client CLI-ISP-MBX-00134 ?",
        "sql": 'SELECT r.id, c.code AS code_client, c.nom AS client, r.date_contact, r.date_insertion, s.description AS statut FROM "starlink"."starlink_support_client_request" AS r JOIN "starlink"."starlink_client" AS c ON r.client_id = c.id LEFT JOIN "starlink"."starlink_support_status" AS s ON s.statut_id = r.statut WHERE c.code ILIKE \'%CLI-ISP-MBX-00134%\' OR c.code_new ILIKE \'%CLI-ISP-MBX-00134%\' ORDER BY r.date_insertion DESC;',
    },
    {
        "question": "Combien de demandes de support y a-t-il par statut ?",
        "sql": 'SELECT COALESCE(s.description, \'Non défini\') AS statut, COUNT(r.id) AS nombre_demandes FROM "starlink"."starlink_support_client_request" AS r LEFT JOIN "starlink"."starlink_support_status" AS s ON s.statut_id = r.statut GROUP BY s.statut_id, s.description ORDER BY nombre_demandes DESC;',
    },
    {
        "question": "Affiche les declarations de clients les plus recentes avec leur statut",
        "sql": 'SELECT d.id, c.code AS code_client, c.nom AS client, d.sujet, d.commentaire, d.date_creation, s.description AS statut FROM "starlink"."starlink_declaration" AS d LEFT JOIN "starlink"."starlink_client" AS c ON d.client_id = c.id LEFT JOIN "starlink"."starlink_declaration_statut" AS s ON d.declaration_statut_id = s.id ORDER BY d.date_creation DESC LIMIT 100;',
    },
    {
        "question": "Quelles sont les déclarations du client CLI-ISP-MBX-00134 ?",
        "sql": 'SELECT d.id, c.code AS code_client, c.nom AS client, d.sujet, d.commentaire, d.date_creation, s.description AS statut FROM "starlink"."starlink_declaration" AS d JOIN "starlink"."starlink_client" AS c ON d.client_id = c.id LEFT JOIN "starlink"."starlink_declaration_statut" AS s ON d.declaration_statut_id = s.id WHERE c.code ILIKE \'%CLI-ISP-MBX-00134%\' OR c.code_new ILIKE \'%CLI-ISP-MBX-00134%\' ORDER BY d.date_creation DESC;',
    },
    {
        "question": "Quelles sont les déclarations en attente ou non résolues ?",
        "sql": 'SELECT d.id, c.code AS code_client, c.nom AS client, c.telephone, d.sujet, d.commentaire, d.date_creation, s.description AS statut FROM "starlink"."starlink_declaration" AS d LEFT JOIN "starlink"."starlink_client" AS c ON d.client_id = c.id JOIN "starlink"."starlink_declaration_statut" AS s ON d.declaration_statut_id = s.id WHERE s.description ILIKE \'%attente%\' OR s.description ILIKE \'%cours%\' ORDER BY d.date_creation DESC LIMIT 100;',
    },
    {
        "question": "Combien de déclarations y a-t-il par statut ?",
        "sql": 'SELECT COALESCE(s.description, \'Non défini\') AS statut, COUNT(d.id) AS nombre_declarations FROM "starlink"."starlink_declaration" AS d LEFT JOIN "starlink"."starlink_declaration_statut" AS s ON d.declaration_statut_id = s.id GROUP BY s.id, s.description ORDER BY nombre_declarations DESC;',
    },
]
