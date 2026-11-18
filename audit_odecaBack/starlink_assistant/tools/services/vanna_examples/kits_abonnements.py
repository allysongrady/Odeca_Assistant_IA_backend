EXAMPLES = [
    {
        "question": "Affiche les kits et abonnements Starlink des clients",
        "sql": 'SELECT a.id, COALESCE(c.code, a.code_client) AS code_client, c.nom AS client, a.kit_number, a.device_id, a.service_line, a.site, tk.nom AS type_kit, ta.description AS type_abonnement, a.statut, a.statut_abonnement, a.periode, a.date_insertion, g.description AS gestionnaire FROM "starlink"."starlink_client_kit_abonnement" AS a LEFT JOIN "starlink"."starlink_client" AS c ON a.client_id = c.id LEFT JOIN "starlink"."starlink_type_kit" AS tk ON a.type_kit_id = tk.id LEFT JOIN "starlink"."starlink_type_abonnement" AS ta ON a.type_abonnement_id = ta.id LEFT JOIN "starlink"."starlink_gestionnaires" AS g ON a.gestionnaire_id = g.id ORDER BY a.date_insertion DESC LIMIT 100;',
    },
    {
        "question": "Quels sont les kits et abonnements du client CLI-ISP-MBX-00134 ?",
        "sql": 'SELECT a.id, COALESCE(c.code, a.code_client) AS code_client, c.nom AS client, a.kit_number, a.device_id, a.service_line, a.site, tk.nom AS type_kit, ta.description AS type_abonnement, ta.prix_ttc, ta.prix_bif, a.statut, a.statut_abonnement, a.periode, a.date_insertion FROM "starlink"."starlink_client_kit_abonnement" AS a LEFT JOIN "starlink"."starlink_client" AS c ON a.client_id = c.id LEFT JOIN "starlink"."starlink_type_kit" AS tk ON a.type_kit_id = tk.id LEFT JOIN "starlink"."starlink_type_abonnement" AS ta ON a.type_abonnement_id = ta.id WHERE c.code ILIKE \'%CLI-ISP-MBX-00134%\' OR c.code_new ILIKE \'%CLI-ISP-MBX-00134%\' OR a.code_client ILIKE \'%CLI-ISP-MBX-00134%\' ORDER BY a.date_insertion DESC;',
    },
    {
        "question": "À quel client appartient le kit KIT123456 ?",
        "sql": 'SELECT a.id, a.kit_number, a.device_id, a.service_line, a.site, COALESCE(c.code, a.code_client) AS code_client, c.nom AS client, c.telephone, c.email, tk.nom AS type_kit, ta.description AS type_abonnement, a.statut, a.statut_abonnement FROM "starlink"."starlink_client_kit_abonnement" AS a LEFT JOIN "starlink"."starlink_client" AS c ON a.client_id = c.id LEFT JOIN "starlink"."starlink_type_kit" AS tk ON a.type_kit_id = tk.id LEFT JOIN "starlink"."starlink_type_abonnement" AS ta ON a.type_abonnement_id = ta.id WHERE a.kit_number ILIKE \'%KIT123456%\' OR a.device_id ILIKE \'%KIT123456%\' OR a.service_line ILIKE \'%KIT123456%\';',
    },
    {
        "question": "Affiche les abonnements Starlink actuellement actifs",
        "sql": 'SELECT a.id, COALESCE(c.code, a.code_client) AS code_client, c.nom AS client, a.kit_number, a.service_line, a.site, tk.nom AS type_kit, ta.description AS type_abonnement, a.statut, a.statut_abonnement, a.periode FROM "starlink"."starlink_client_kit_abonnement" AS a LEFT JOIN "starlink"."starlink_client" AS c ON a.client_id = c.id LEFT JOIN "starlink"."starlink_type_kit" AS tk ON a.type_kit_id = tk.id LEFT JOIN "starlink"."starlink_type_abonnement" AS ta ON a.type_abonnement_id = ta.id WHERE a.statut_abonnement ILIKE \'%actif%\' OR a.statut ILIKE \'%actif%\' ORDER BY c.nom LIMIT 100;',
    },
    {
        "question": "Quels sont les abonnements suspendus ou inactifs ?",
        "sql": 'SELECT a.id, COALESCE(c.code, a.code_client) AS code_client, c.nom AS client, c.telephone, a.kit_number, a.service_line, a.site, ta.description AS type_abonnement, a.statut, a.statut_abonnement, a.periode FROM "starlink"."starlink_client_kit_abonnement" AS a LEFT JOIN "starlink"."starlink_client" AS c ON a.client_id = c.id LEFT JOIN "starlink"."starlink_type_abonnement" AS ta ON a.type_abonnement_id = ta.id WHERE a.statut_abonnement ILIKE \'%suspendu%\' OR a.statut_abonnement ILIKE \'%inactif%\' OR a.statut ILIKE \'%suspendu%\' OR a.statut ILIKE \'%inactif%\' ORDER BY a.date_insertion DESC LIMIT 100;',
    },
    {
        "question": "Affiche les types de kits disponibles avec leurs prix",
        "sql": 'SELECT id, nom, description, prix, htva, tva, ttc FROM "starlink"."starlink_type_kit" ORDER BY id;',
    },
    {
        "question": "Affiche les types d'abonnements disponibles et leurs tarifs",
        "sql": 'SELECT id, description, prix_htva, tva, prix_ttc, prix_bif FROM "starlink"."starlink_type_abonnement" ORDER BY id;',
    },
    {
        "question": "Combien de kits sont déployés par type de kit ?",
        "sql": 'SELECT COALESCE(tk.nom, \'Non défini\') AS type_kit, COUNT(a.id) AS nombre_kits FROM "starlink"."starlink_client_kit_abonnement" AS a LEFT JOIN "starlink"."starlink_type_kit" AS tk ON a.type_kit_id = tk.id GROUP BY tk.id, tk.nom ORDER BY nombre_kits DESC;',
    },
    {
        "question": "Combien d'abonnements y a-t-il par type d'abonnement ?",
        "sql": 'SELECT COALESCE(ta.description, \'Non défini\') AS type_abonnement, COUNT(a.id) AS nombre_abonnements FROM "starlink"."starlink_client_kit_abonnement" AS a LEFT JOIN "starlink"."starlink_type_abonnement" AS ta ON a.type_abonnement_id = ta.id GROUP BY ta.id, ta.description ORDER BY nombre_abonnements DESC;',
    },
    {
        "question": "Combien d'abonnements y a-t-il par statut d'abonnement ?",
        "sql": 'SELECT COALESCE(statut_abonnement, \'Non défini\') AS statut_abonnement, COUNT(id) AS nombre_abonnements FROM "starlink"."starlink_client_kit_abonnement" GROUP BY statut_abonnement ORDER BY nombre_abonnements DESC;',
    },
    {
        "question": "Quels sont les kits et abonnements suivis par chaque gestionnaire ?",
        "sql": 'SELECT COALESCE(g.description, \'Non assigné\') AS gestionnaire, COUNT(a.id) AS nombre_kits_abonnements FROM "starlink"."starlink_client_kit_abonnement" AS a LEFT JOIN "starlink"."starlink_gestionnaires" AS g ON a.gestionnaire_id = g.id GROUP BY g.id, g.description ORDER BY nombre_kits_abonnements DESC;',
    },
]