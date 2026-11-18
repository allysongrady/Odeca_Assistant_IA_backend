EXAMPLES = [
    {
        "question": "Affiche les installations Starlink les plus recentes",
        "sql": 'SELECT i.id, COALESCE(c.code, a.code_client) AS code_client, c.nom AS client, a.kit_number, a.service_line, a.site, i.date_insertion, i.date_installation, i.statut FROM "starlink"."starlink_installation" AS i LEFT JOIN "starlink"."starlink_client" AS c ON i.client_id = c.id LEFT JOIN "starlink"."starlink_client_kit_abonnement" AS a ON i.abonnement_id = a.id ORDER BY i.date_insertion DESC LIMIT 100;',
    },
    {
        "question": "Quelles sont les installations effectuées pour le client CLI-ISP-MBX-00134 ?",
        "sql": 'SELECT i.id, c.code AS code_client, c.nom AS client, a.kit_number, a.device_id, a.service_line, a.site, i.date_installation, i.date_insertion, i.statut FROM "starlink"."starlink_installation" AS i JOIN "starlink"."starlink_client" AS c ON i.client_id = c.id LEFT JOIN "starlink"."starlink_client_kit_abonnement" AS a ON i.abonnement_id = a.id WHERE c.code ILIKE \'%CLI-ISP-MBX-00134%\' OR c.code_new ILIKE \'%CLI-ISP-MBX-00134%\' OR a.code_client ILIKE \'%CLI-ISP-MBX-00134%\' ORDER BY i.date_insertion DESC;',
    },
    {
        "question": "Affiche les détails de l'installation du kit KIT123456",
        "sql": 'SELECT i.id, COALESCE(c.code, a.code_client) AS code_client, c.nom AS client, c.telephone, a.kit_number, a.device_id, a.service_line, a.site, i.date_installation, i.date_insertion, i.statut FROM "starlink"."starlink_installation" AS i LEFT JOIN "starlink"."starlink_client_kit_abonnement" AS a ON i.abonnement_id = a.id LEFT JOIN "starlink"."starlink_client" AS c ON COALESCE(i.client_id, a.client_id) = c.id WHERE a.kit_number ILIKE \'%KIT123456%\' OR a.device_id ILIKE \'%KIT123456%\';',
    },
    {
        "question": "Quelles sont les installations en attente ou non encore terminées ?",
        "sql": 'SELECT i.id, COALESCE(c.code, a.code_client) AS code_client, c.nom AS client, c.telephone, a.kit_number, a.site, i.date_insertion, i.statut FROM "starlink"."starlink_installation" AS i LEFT JOIN "starlink"."starlink_client" AS c ON i.client_id = c.id LEFT JOIN "starlink"."starlink_client_kit_abonnement" AS a ON i.abonnement_id = a.id WHERE i.statut ILIKE \'%attente%\' OR i.statut ILIKE \'%cours%\' OR i.date_installation IS NULL ORDER BY i.date_insertion ASC LIMIT 100;',
    },
    {
        "question": "Combien d'installations ont été réalisées par statut ?",
        "sql": 'SELECT COALESCE(statut, \'Non défini\') AS statut, COUNT(id) AS nombre_installations FROM "starlink"."starlink_installation" GROUP BY statut ORDER BY nombre_installations DESC;',
    },
    {
        "question": "Affiche les validations des installations avec les informations du client et du validateur",
        "sql": 'SELECT v.id, v.installation_id, COALESCE(c.code, a.code_client) AS code_client, c.nom AS client, a.kit_number, a.site, v.statut AS statut_validation, v.commentaire, v.date_validation, v.date_insertion, u.username AS validateur FROM "starlink"."starlink_installation_validation" AS v JOIN "starlink"."starlink_installation" AS i ON v.installation_id = i.id LEFT JOIN "starlink"."starlink_client" AS c ON i.client_id = c.id LEFT JOIN "starlink"."starlink_client_kit_abonnement" AS a ON i.abonnement_id = a.id LEFT JOIN "public"."admin_user" AS u ON v.user_id = u.id ORDER BY v.date_insertion DESC LIMIT 100;',
    },
    {
        "question": "Quelles sont les validations d'installation du client CLI-ISP-MBX-00134 ?",
        "sql": 'SELECT v.id, v.installation_id, c.code AS code_client, c.nom AS client, a.kit_number, v.statut AS statut_validation, v.commentaire, v.date_validation FROM "starlink"."starlink_installation_validation" AS v JOIN "starlink"."starlink_installation" AS i ON v.installation_id = i.id JOIN "starlink"."starlink_client" AS c ON i.client_id = c.id LEFT JOIN "starlink"."starlink_client_kit_abonnement" AS a ON i.abonnement_id = a.id WHERE c.code ILIKE \'%CLI-ISP-MBX-00134%\' OR c.code_new ILIKE \'%CLI-ISP-MBX-00134%\' ORDER BY v.date_insertion DESC;',
    },
    {
        "question": "Quelles sont les installations déjà validées ?",
        "sql": 'SELECT v.id, i.id AS installation_id, COALESCE(c.code, a.code_client) AS code_client, c.nom AS client, a.kit_number, a.site, v.date_validation, v.commentaire FROM "starlink"."starlink_installation_validation" AS v JOIN "starlink"."starlink_installation" AS i ON v.installation_id = i.id LEFT JOIN "starlink"."starlink_client" AS c ON i.client_id = c.id LEFT JOIN "starlink"."starlink_client_kit_abonnement" AS a ON i.abonnement_id = a.id WHERE v.statut ILIKE \'%valid%\' OR v.date_validation IS NOT NULL ORDER BY v.date_validation DESC LIMIT 100;',
    },
]