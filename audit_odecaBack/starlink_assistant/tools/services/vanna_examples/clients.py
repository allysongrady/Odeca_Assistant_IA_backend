EXAMPLES = [
    {
        "question": "Affiche la liste des clients Starlink",
        "sql": 'SELECT id, code, code_new, nom, telephone, email, nif, is_active FROM "starlink"."starlink_client" ORDER BY nom LIMIT 100;',
    },
    {
        "question": "Quelles sont les informations du client ayant le code CLI-ISP-MBX-00134 ?",
        "sql": 'SELECT id, code, code_new, nom, telephone, email, nif, adresse, personne_contact, is_active FROM "starlink"."starlink_client" WHERE code ILIKE \'%CLI-ISP-MBX-00134%\' OR code_new ILIKE \'%CLI-ISP-MBX-00134%\';',
    },
    {
        "question": "Quel est l'email du client ayant l'id numéro 2 ?",
        "sql": 'SELECT id, code, nom, email, telephone FROM "starlink"."starlink_client" WHERE id = 2;',
    },
    {
        "question": "Quel est le numéro de téléphone du client CLI-ISP-MBX-00303 ?",
        "sql": 'SELECT id, code, nom, telephone, email FROM "starlink"."starlink_client" WHERE code ILIKE \'%CLI-ISP-MBX-00303%\' OR code_new ILIKE \'%CLI-ISP-MBX-00303%\';',
    },
    {
        "question": "Recherche le client nommé Jean Dupont",
        "sql": 'SELECT id, code, code_new, nom, telephone, email, nif, adresse, is_active FROM "starlink"."starlink_client" WHERE nom ILIKE \'%Jean Dupont%\' ORDER BY nom LIMIT 50;',
    },
    {
        "question": "Trouve le client ayant le NIF 4000123456",
        "sql": 'SELECT id, code, code_new, nom, nif, telephone, email, adresse, is_active FROM "starlink"."starlink_client" WHERE nif ILIKE \'%4000123456%\';',
    },
    {
        "question": "Quel client correspond au numéro de téléphone 79123456 ?",
        "sql": 'SELECT id, code, code_new, nom, telephone, email, adresse, personne_contact FROM "starlink"."starlink_client" WHERE telephone ILIKE \'%79123456%\' OR reference_telephone ILIKE \'%79123456%\';',
    },
    {
        "question": "Qui est la personne de contact et la référence du client CLI-ISP-MBX-00134 ?",
        "sql": 'SELECT code, code_new, nom, personne_contact, telephone, email, reference_nom, reference_telephone, reference_email FROM "starlink"."starlink_client" WHERE code ILIKE \'%CLI-ISP-MBX-00134%\' OR code_new ILIKE \'%CLI-ISP-MBX-00134%\';',
    },
    {
        "question": "Quelle est l'adresse et la localisation du client CLI-ISP-MBX-00134 ?",
        "sql": 'SELECT c.code, c.code_new, c.nom, c.adresse, p."PROVINCE_NAME" AS province, co."COMMUNE_NAME" AS commune, z."ZONE_NAME" AS zone, col."COLLINE_NAME" AS colline FROM "starlink"."starlink_client" AS c LEFT JOIN "public"."syst_provinces" AS p ON c.province_id = p."PROVINCE_ID" LEFT JOIN "public"."syst_communes" AS co ON c.commune_id = co."COMMUNE_ID" LEFT JOIN "public"."syst_zones" AS z ON c.zone_id = z."ZONE_ID" LEFT JOIN "public"."syst_collines" AS col ON c.colline_id = col."COLLINE_ID" WHERE c.code ILIKE \'%CLI-ISP-MBX-00134%\' OR c.code_new ILIKE \'%CLI-ISP-MBX-00134%\';',
    },
    {
        "question": "Affiche les clients avec leur type, leur nature et leur canal d'acquisition",
        "sql": 'SELECT c.id, c.code, c.code_new, c.nom, tc.description AS type_client, cn.description AS nature_client, ca.description AS canal, c.telephone, c.email, c.is_active FROM "starlink"."starlink_client" AS c LEFT JOIN "starlink"."starlink_type_client" AS tc ON c.type_client = tc.id LEFT JOIN "starlink"."starlink_client_nature" AS cn ON c.nature_client_id = cn.id LEFT JOIN "starlink"."starlink_canaux" AS ca ON c.referral_source_id = ca.id ORDER BY c.nom LIMIT 100;',
    },
    {
        "question": "Quels sont les clients situés dans la province de Bujumbura ?",
        "sql": 'SELECT c.id, c.code, c.code_new, c.nom, c.telephone, c.email, c.adresse, p."PROVINCE_NAME" AS province, co."COMMUNE_NAME" AS commune FROM "starlink"."starlink_client" AS c LEFT JOIN "public"."syst_provinces" AS p ON c.province_id = p."PROVINCE_ID" LEFT JOIN "public"."syst_communes" AS co ON c.commune_id = co."COMMUNE_ID" WHERE p."PROVINCE_NAME" ILIKE \'%Bujumbura%\' ORDER BY c.nom LIMIT 100;',
    },
    {
        "question": "Combien de clients Starlink sont enregistrés au total ?",
        "sql": 'SELECT COUNT(*) AS total_clients FROM "starlink"."starlink_client";',
    },
    {
        "question": "Combien de clients actifs avons-nous ?",
        "sql": 'SELECT COUNT(*) AS total_clients_actifs FROM "starlink"."starlink_client" WHERE is_active = TRUE;',
    },
    {
        "question": "Affiche la liste des clients inactifs",
        "sql": 'SELECT id, code, code_new, nom, telephone, email, nif FROM "starlink"."starlink_client" WHERE is_active = FALSE ORDER BY nom LIMIT 100;',
    },
    {
        "question": "Combien de clients avons-nous par nature de client ?",
        "sql": 'SELECT COALESCE(cn.description, \'Non défini\') AS nature_client, COUNT(c.id) AS nombre_clients FROM "starlink"."starlink_client" AS c LEFT JOIN "starlink"."starlink_client_nature" AS cn ON c.nature_client_id = cn.id GROUP BY cn.id, cn.description ORDER BY nombre_clients DESC;',
    },
    {
        "question": "Combien de clients avons-nous par type de client ?",
        "sql": 'SELECT COALESCE(tc.description, \'Non défini\') AS type_client, COUNT(c.id) AS nombre_clients FROM "starlink"."starlink_client" AS c LEFT JOIN "starlink"."starlink_type_client" AS tc ON c.type_client = tc.id GROUP BY tc.id, tc.description ORDER BY nombre_clients DESC;',
    },
    {
        "question": "Combien de clients avons-nous par province ?",
        "sql": 'SELECT COALESCE(p."PROVINCE_NAME", \'Non défini\') AS province, COUNT(c.id) AS nombre_clients FROM "starlink"."starlink_client" AS c LEFT JOIN "public"."syst_provinces" AS p ON c.province_id = p."PROVINCE_ID" GROUP BY p."PROVINCE_ID", p."PROVINCE_NAME" ORDER BY nombre_clients DESC;',
    },
    {
        "question": "Quels clients ont plusieurs abonnements ?",
        "sql": 'SELECT id, code, code_new, nom, telephone, email, nombre_abo FROM "starlink"."starlink_client" WHERE COALESCE(nombre_abo, 0) > 1 ORDER BY nombre_abo DESC, nom LIMIT 100;',
    },
]
