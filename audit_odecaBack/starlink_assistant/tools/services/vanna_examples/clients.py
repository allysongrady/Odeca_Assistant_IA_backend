EXAMPLES = [
    {
        "question": "Affiche la liste des clients Starlink",
        "sql": """SELECT id, code, code_new, nom, telephone, email, nif, is_active FROM "starlink"."starlink_client" ORDER BY nom LIMIT 100;""",
    },
    {
        "question": "Donne-moi toutes les informations détaillées du client CLI-ISP-MBX-00134",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, tc.description AS type_client, cn.description AS nature_client, ca.description AS canal, c.nif, c.telephone, c.email, c.adresse, p."PROVINCE_NAME" AS province, co."COMMUNE_NAME" AS commune, z."ZONE_NAME" AS zone, col."COLLINE_NAME" AS colline, c.personne_contact, c.reference_nom, c.reference_telephone, c.reference_email, c.nombre_abo, c.is_active FROM "starlink"."starlink_client" AS c LEFT JOIN "starlink"."starlink_type_client" AS tc ON c.type_client = tc.id LEFT JOIN "starlink"."starlink_client_nature" AS cn ON c.nature_client_id = cn.id LEFT JOIN "starlink"."starlink_canaux" AS ca ON c.referral_source_id = ca.id LEFT JOIN "public"."syst_provinces" AS p ON c.province_id = p."PROVINCE_ID" LEFT JOIN "public"."syst_communes" AS co ON c.commune_id = co."COMMUNE_ID" LEFT JOIN "public"."syst_zones" AS z ON c.zone_id = z."ZONE_ID" LEFT JOIN "public"."syst_collines" AS col ON c.colline_id = col."COLLINE_ID" WHERE c.code ILIKE '%CLI-ISP-MBX-00134%' OR c.code_new ILIKE '%CLI-ISP-MBX-00134%';""",
    },
    {
        "question": "Donne-moi toutes les informations personnelles du client UNICEF/GAVI",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, tc.description AS type_client, cn.description AS nature_client, ca.description AS canal, c.nif, c.telephone, c.email, c.adresse, p."PROVINCE_NAME" AS province, co."COMMUNE_NAME" AS commune, z."ZONE_NAME" AS zone, col."COLLINE_NAME" AS colline, c.personne_contact, c.reference_nom, c.reference_telephone, c.reference_email, c.nombre_abo, c.is_active FROM "starlink"."starlink_client" AS c LEFT JOIN "starlink"."starlink_type_client" AS tc ON c.type_client = tc.id LEFT JOIN "starlink"."starlink_client_nature" AS cn ON c.nature_client_id = cn.id LEFT JOIN "starlink"."starlink_canaux" AS ca ON c.referral_source_id = ca.id LEFT JOIN "public"."syst_provinces" AS p ON c.province_id = p."PROVINCE_ID" LEFT JOIN "public"."syst_communes" AS co ON c.commune_id = co."COMMUNE_ID" LEFT JOIN "public"."syst_zones" AS z ON c.zone_id = z."ZONE_ID" LEFT JOIN "public"."syst_collines" AS col ON c.colline_id = col."COLLINE_ID" WHERE c.nom ILIKE '%UNICEF/GAVI%' OR c.code ILIKE '%UNICEF/GAVI%' OR c.code_new ILIKE '%UNICEF/GAVI%';""",
    },
    {
        "question": "Affiche la fiche complète du client numéro 15",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, tc.description AS type_client, cn.description AS nature_client, ca.description AS canal, c.nif, c.telephone, c.email, c.adresse, p."PROVINCE_NAME" AS province, co."COMMUNE_NAME" AS commune, z."ZONE_NAME" AS zone, col."COLLINE_NAME" AS colline, c.personne_contact, c.reference_nom, c.reference_telephone, c.reference_email, c.nombre_abo, c.is_active FROM "starlink"."starlink_client" AS c LEFT JOIN "starlink"."starlink_type_client" AS tc ON c.type_client = tc.id LEFT JOIN "starlink"."starlink_client_nature" AS cn ON c.nature_client_id = cn.id LEFT JOIN "starlink"."starlink_canaux" AS ca ON c.referral_source_id = ca.id LEFT JOIN "public"."syst_provinces" AS p ON c.province_id = p."PROVINCE_ID" LEFT JOIN "public"."syst_communes" AS co ON c.commune_id = co."COMMUNE_ID" LEFT JOIN "public"."syst_zones" AS z ON c.zone_id = z."ZONE_ID" LEFT JOIN "public"."syst_collines" AS col ON c.colline_id = col."COLLINE_ID" WHERE c.id = 15;""",
    },
    {
        "question": "Liste les 20 premiers clients par ordre alphabétique",
        "sql": """SELECT id, code, code_new, nom, telephone, email, is_active FROM "starlink"."starlink_client" ORDER BY nom ASC LIMIT 20;""",
    },
    {
        "question": "Affiche les derniers clients enregistrés",
        "sql": """SELECT id, code, code_new, nom, telephone, email, is_active FROM "starlink"."starlink_client" ORDER BY id DESC LIMIT 30;""",
    },
    {
        "question": "Affiche tous les clients avec leurs codes ancien et nouveau",
        "sql": """SELECT id, code AS ancien_code, code_new AS nouveau_code, nom, is_active FROM "starlink"."starlink_client" ORDER BY nom LIMIT 100;""",
    },
    {
        "question": "Quels clients n'ont pas encore de nouveau code code_new ?",
        "sql": """SELECT id, code, nom, telephone, email, is_active FROM "starlink"."starlink_client" WHERE code_new IS NULL OR TRIM(code_new) = '' ORDER BY nom LIMIT 100;""",
    },
    {
        "question": "Quels clients ont un nouveau code code_new renseigné ?",
        "sql": """SELECT id, code, code_new, nom, telephone, email, is_active FROM "starlink"."starlink_client" WHERE code_new IS NOT NULL AND TRIM(code_new) <> '' ORDER BY nom LIMIT 100;""",
    },
    {
        "question": "Affiche la liste complète des clients avec type, nature, canal et province",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, tc.description AS type_client, cn.description AS nature_client, ca.description AS canal, p."PROVINCE_NAME" AS province, c.telephone, c.email, c.is_active FROM "starlink"."starlink_client" AS c LEFT JOIN "starlink"."starlink_type_client" AS tc ON c.type_client = tc.id LEFT JOIN "starlink"."starlink_client_nature" AS cn ON c.nature_client_id = cn.id LEFT JOIN "starlink"."starlink_canaux" AS ca ON c.referral_source_id = ca.id LEFT JOIN "public"."syst_provinces" AS p ON c.province_id = p."PROVINCE_ID" ORDER BY c.nom LIMIT 100;""",
    },

    # --- 2. RECHERCHE PAR IDENTIFIANT, CODE, NOM, NIF, TÉLÉPHONE, EMAIL ---
    {
        "question": "Quelles sont les informations du client ayant le code CLI-ISP-MBX-00134 ?",
        "sql": """SELECT id, code, code_new, nom, telephone, email, nif, adresse, personne_contact, is_active FROM "starlink"."starlink_client" WHERE code ILIKE '%CLI-ISP-MBX-00134%' OR code_new ILIKE '%CLI-ISP-MBX-00134%';""",
    },
    {
        "question": "Quel est l'email du client ayant l'id numéro 2 ?",
        "sql": """SELECT id, code, code_new, nom, email, telephone FROM "starlink"."starlink_client" WHERE id = 2;""",
    },
    {
        "question": "Quel est le numéro de téléphone du client CLI-ISP-MBX-00303 ?",
        "sql": """SELECT id, code, code_new, nom, telephone, reference_telephone, email FROM "starlink"."starlink_client" WHERE code ILIKE '%CLI-ISP-MBX-00303%' OR code_new ILIKE '%CLI-ISP-MBX-00303%';""",
    },
    {
        "question": "Recherche le client nommé Jean Dupont",
        "sql": """SELECT id, code, code_new, nom, telephone, email, nif, adresse, is_active FROM "starlink"."starlink_client" WHERE nom ILIKE '%Jean Dupont%' ORDER BY nom LIMIT 50;""",
    },
    {
        "question": "Trouve tous les clients dont le nom contient Banque",
        "sql": """SELECT id, code, code_new, nom, telephone, email, nif, is_active FROM "starlink"."starlink_client" WHERE nom ILIKE '%Banque%' ORDER BY nom LIMIT 100;""",
    },
    {
        "question": "Trouve tous les clients dont le nom commence par UNICEF",
        "sql": """SELECT id, code, code_new, nom, telephone, email, nif, is_active FROM "starlink"."starlink_client" WHERE nom ILIKE 'UNICEF%' ORDER BY nom LIMIT 50;""",
    },
    {
        "question": "Quel est le code client de Brarudi ?",
        "sql": """SELECT id, code, code_new, nom, telephone, email, is_active FROM "starlink"."starlink_client" WHERE nom ILIKE '%Brarudi%';""",
    },
    {
        "question": "Quel est le nom du client associé au code CLI0000-MBX ?",
        "sql": """SELECT id, code, code_new, nom, telephone, email, is_active FROM "starlink"."starlink_client" WHERE code ILIKE '%CLI0000-MBX%' OR code_new ILIKE '%CLI0000-MBX%';""",
    },
    {
        "question": "Trouve le client ayant le NIF 4000123456",
        "sql": """SELECT id, code, code_new, nom, nif, telephone, email, adresse, is_active FROM "starlink"."starlink_client" WHERE nif ILIKE '%4000123456%';""",
    },
    {
        "question": "Quel est le NIF du client Ecobank ?",
        "sql": """SELECT id, code, code_new, nom, nif, telephone, email FROM "starlink"."starlink_client" WHERE nom ILIKE '%Ecobank%';""",
    },
    {
        "question": "Quel client correspond au numéro de téléphone 79123456 ?",
        "sql": """SELECT id, code, code_new, nom, telephone, email, adresse, personne_contact, reference_nom, reference_telephone FROM "starlink"."starlink_client" WHERE telephone ILIKE '%79123456%' OR reference_telephone ILIKE '%79123456%';""",
    },
    {
        "question": "Quel client utilise l'adresse email contact@exemple.bi ?",
        "sql": """SELECT id, code, code_new, nom, telephone, email, reference_email, adresse FROM "starlink"."starlink_client" WHERE email ILIKE '%contact@exemple.bi%' OR reference_email ILIKE '%contact@exemple.bi%';""",
    },
    {
        "question": "Recherche les clients ayant une adresse email Gmail",
        "sql": """SELECT id, code, code_new, nom, email, telephone, is_active FROM "starlink"."starlink_client" WHERE email ILIKE '%@gmail.com%' ORDER BY nom LIMIT 100;""",
    },
    {
        "question": "Trouve le client dont la personne de contact s'appelle Patrick",
        "sql": """SELECT id, code, code_new, nom, personne_contact, telephone, email, reference_nom FROM "starlink"."starlink_client" WHERE personne_contact ILIKE '%Patrick%' OR reference_nom ILIKE '%Patrick%' ORDER BY nom LIMIT 50;""",
    },
    {
        "question": "Qui est la personne de contact et la référence du client CLI-ISP-MBX-00134 ?",
        "sql": """SELECT code, code_new, nom, personne_contact, telephone, email, reference_nom, reference_telephone, reference_email FROM "starlink"."starlink_client" WHERE code ILIKE '%CLI-ISP-MBX-00134%' OR code_new ILIKE '%CLI-ISP-MBX-00134%';""",
    },

    # --- 3. LOCALISATION GÉOGRAPHIQUE (PROVINCE, COMMUNE, ZONE, COLLINE, ADRESSE) ---
    {
        "question": "Quelle est l'adresse et la localisation du client CLI-ISP-MBX-00134 ?",
        "sql": """SELECT c.code, c.code_new, c.nom, c.adresse, p."PROVINCE_NAME" AS province, co."COMMUNE_NAME" AS commune, z."ZONE_NAME" AS zone, col."COLLINE_NAME" AS colline FROM "starlink"."starlink_client" AS c LEFT JOIN "public"."syst_provinces" AS p ON c.province_id = p."PROVINCE_ID" LEFT JOIN "public"."syst_communes" AS co ON c.commune_id = co."COMMUNE_ID" LEFT JOIN "public"."syst_zones" AS z ON c.zone_id = z."ZONE_ID" LEFT JOIN "public"."syst_collines" AS col ON c.colline_id = col."COLLINE_ID" WHERE c.code ILIKE '%CLI-ISP-MBX-00134%' OR c.code_new ILIKE '%CLI-ISP-MBX-00134%';""",
    },
    {
        "question": "Quels sont les clients situés dans la province de Bujumbura ?",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, c.telephone, c.email, c.adresse, p."PROVINCE_NAME" AS province, co."COMMUNE_NAME" AS commune FROM "starlink"."starlink_client" AS c LEFT JOIN "public"."syst_provinces" AS p ON c.province_id = p."PROVINCE_ID" LEFT JOIN "public"."syst_communes" AS co ON c.commune_id = co."COMMUNE_ID" WHERE p."PROVINCE_NAME" ILIKE '%Bujumbura%' ORDER BY c.nom LIMIT 100;""",
    },
    {
        "question": "Liste les clients enregistrés dans la province de Gitega",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, c.telephone, c.email, c.adresse, p."PROVINCE_NAME" AS province, co."COMMUNE_NAME" AS commune FROM "starlink"."starlink_client" AS c LEFT JOIN "public"."syst_provinces" AS p ON c.province_id = p."PROVINCE_ID" LEFT JOIN "public"."syst_communes" AS co ON c.commune_id = co."COMMUNE_ID" WHERE p."PROVINCE_NAME" ILIKE '%Gitega%' ORDER BY c.nom LIMIT 100;""",
    },
    {
        "question": "Quels sont les clients situés dans la province de Ngozi ?",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, c.telephone, c.email, c.adresse, p."PROVINCE_NAME" AS province, co."COMMUNE_NAME" AS commune FROM "starlink"."starlink_client" AS c LEFT JOIN "public"."syst_provinces" AS p ON c.province_id = p."PROVINCE_ID" LEFT JOIN "public"."syst_communes" AS co ON c.commune_id = co."COMMUNE_ID" WHERE p."PROVINCE_NAME" ILIKE '%Ngozi%' ORDER BY c.nom LIMIT 100;""",
    },
    {
        "question": "Quels clients se trouvent dans la commune de Mukaza ?",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, c.telephone, c.email, c.adresse, p."PROVINCE_NAME" AS province, co."COMMUNE_NAME" AS commune, z."ZONE_NAME" AS zone FROM "starlink"."starlink_client" AS c LEFT JOIN "public"."syst_provinces" AS p ON c.province_id = p."PROVINCE_ID" LEFT JOIN "public"."syst_communes" AS co ON c.commune_id = co."COMMUNE_ID" LEFT JOIN "public"."syst_zones" AS z ON c.zone_id = z."ZONE_ID" WHERE co."COMMUNE_NAME" ILIKE '%Mukaza%' ORDER BY c.nom LIMIT 100;""",
    },
    {
        "question": "Affiche les clients de la commune de Ntahangwa",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, c.telephone, c.email, c.adresse, p."PROVINCE_NAME" AS province, co."COMMUNE_NAME" AS commune, z."ZONE_NAME" AS zone FROM "starlink"."starlink_client" AS c LEFT JOIN "public"."syst_provinces" AS p ON c.province_id = p."PROVINCE_ID" LEFT JOIN "public"."syst_communes" AS co ON c.commune_id = co."COMMUNE_ID" LEFT JOIN "public"."syst_zones" AS z ON c.zone_id = z."ZONE_ID" WHERE co."COMMUNE_NAME" ILIKE '%Ntahangwa%' ORDER BY c.nom LIMIT 100;""",
    },
    {
        "question": "Quels clients sont dans la commune de Muha ?",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, c.telephone, c.email, c.adresse, p."PROVINCE_NAME" AS province, co."COMMUNE_NAME" AS commune, z."ZONE_NAME" AS zone FROM "starlink"."starlink_client" AS c LEFT JOIN "public"."syst_provinces" AS p ON c.province_id = p."PROVINCE_ID" LEFT JOIN "public"."syst_communes" AS co ON c.commune_id = co."COMMUNE_ID" LEFT JOIN "public"."syst_zones" AS z ON c.zone_id = z."ZONE_ID" WHERE co."COMMUNE_NAME" ILIKE '%Muha%' ORDER BY c.nom LIMIT 100;""",
    },
    {
        "question": "Quels clients sont situés dans la zone de Rohero ?",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, c.telephone, c.adresse, p."PROVINCE_NAME" AS province, co."COMMUNE_NAME" AS commune, z."ZONE_NAME" AS zone, col."COLLINE_NAME" AS colline FROM "starlink"."starlink_client" AS c LEFT JOIN "public"."syst_provinces" AS p ON c.province_id = p."PROVINCE_ID" LEFT JOIN "public"."syst_communes" AS co ON c.commune_id = co."COMMUNE_ID" LEFT JOIN "public"."syst_zones" AS z ON c.zone_id = z."ZONE_ID" LEFT JOIN "public"."syst_collines" AS col ON c.colline_id = col."COLLINE_ID" WHERE z."ZONE_NAME" ILIKE '%Rohero%' ORDER BY c.nom LIMIT 100;""",
    },
    {
        "question": "Quels clients sont basés sur la colline ou quartier Kigobe ?",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, c.telephone, c.adresse, z."ZONE_NAME" AS zone, col."COLLINE_NAME" AS colline FROM "starlink"."starlink_client" AS c LEFT JOIN "public"."syst_zones" AS z ON c.zone_id = z."ZONE_ID" LEFT JOIN "public"."syst_collines" AS col ON c.colline_id = col."COLLINE_ID" WHERE col."COLLINE_NAME" ILIKE '%Kigobe%' OR c.adresse ILIKE '%Kigobe%' ORDER BY c.nom LIMIT 100;""",
    },
    {
        "question": "Recherche les clients dont l'adresse mentionne Kiriri",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, c.telephone, c.adresse, p."PROVINCE_NAME" AS province, co."COMMUNE_NAME" AS commune FROM "starlink"."starlink_client" AS c LEFT JOIN "public"."syst_provinces" AS p ON c.province_id = p."PROVINCE_ID" LEFT JOIN "public"."syst_communes" AS co ON c.commune_id = co."COMMUNE_ID" WHERE c.adresse ILIKE '%Kiriri%' ORDER BY c.nom LIMIT 100;""",
    },
    {
        "question": "Quels clients sont en dehors de Bujumbura ?",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, c.telephone, p."PROVINCE_NAME" AS province, co."COMMUNE_NAME" AS commune FROM "starlink"."starlink_client" AS c LEFT JOIN "public"."syst_provinces" AS p ON c.province_id = p."PROVINCE_ID" LEFT JOIN "public"."syst_communes" AS co ON c.commune_id = co."COMMUNE_ID" WHERE p."PROVINCE_NAME" IS NOT NULL AND p."PROVINCE_NAME" NOT ILIKE '%Bujumbura%' ORDER BY p."PROVINCE_NAME", c.nom LIMIT 100;""",
    },

    # --- 4. STATUTS ACTIFS / INACTIFS ---
    {
        "question": "Affiche la liste des clients actifs",
        "sql": """SELECT id, code, code_new, nom, telephone, email, nif, nombre_abo FROM "starlink"."starlink_client" WHERE is_active = TRUE ORDER BY nom LIMIT 100;""",
    },
    {
        "question": "Affiche la liste des clients inactifs",
        "sql": """SELECT id, code, code_new, nom, telephone, email, nif, nombre_abo FROM "starlink"."starlink_client" WHERE is_active = FALSE ORDER BY nom LIMIT 100;""",
    },
    {
        "question": "Le client CLI-ISP-MBX-00134 est-il actif ?",
        "sql": """SELECT id, code, code_new, nom, is_active, nombre_abo FROM "starlink"."starlink_client" WHERE code ILIKE '%CLI-ISP-MBX-00134%' OR code_new ILIKE '%CLI-ISP-MBX-00134%';""",
    },
    {
        "question": "Le client UNICEF/GAVI est-il actif ?",
        "sql": """SELECT id, code, code_new, nom, is_active, nombre_abo FROM "starlink"."starlink_client" WHERE nom ILIKE '%UNICEF/GAVI%';""",
    },
    {
        "question": "Combien de clients Starlink sont enregistrés au total ?",
        "sql": """SELECT COUNT(*) AS total_clients FROM "starlink"."starlink_client";""",
    },
    {
        "question": "Combien de clients actifs avons-nous ?",
        "sql": """SELECT COUNT(*) AS total_clients_actifs FROM "starlink"."starlink_client" WHERE is_active = TRUE;""",
    },
    {
        "question": "Combien de clients inactifs avons-nous ?",
        "sql": """SELECT COUNT(*) AS total_clients_inactifs FROM "starlink"."starlink_client" WHERE is_active = FALSE;""",
    },
    {
        "question": "Donne la répartition des clients entre actifs et inactifs",
        "sql": """SELECT CASE WHEN is_active = TRUE THEN 'Actif' ELSE 'Inactif' END AS statut, COUNT(*) AS nombre_clients FROM "starlink"."starlink_client" GROUP BY is_active ORDER BY nombre_clients DESC;""",
    },
    {
        "question": "Quel est le pourcentage de clients actifs ?",
        "sql": """SELECT COUNT(*) AS total_clients, COUNT(*) FILTER (WHERE is_active = TRUE) AS clients_actifs, ROUND(100.0 * COUNT(*) FILTER (WHERE is_active = TRUE) / NULLIF(COUNT(*), 0), 2) AS pourcentage_actifs FROM "starlink"."starlink_client";""",
    },

    # --- 5. TYPE DE CLIENT, NATURE DE CLIENT & CANAL D'ACQUISITION ---
    {
        "question": "Quels sont tous les types de clients disponibles ?",
        "sql": """SELECT id, description FROM "starlink"."starlink_type_client" ORDER BY description;""",
    },
    {
        "question": "Quelles sont toutes les natures de clients disponibles ?",
        "sql": """SELECT id, description FROM "starlink"."starlink_client_nature" ORDER BY description;""",
    },
    {
        "question": "Quels sont tous les canaux d'acquisition des clients ?",
        "sql": """SELECT id, description FROM "starlink"."starlink_canaux" ORDER BY description;""",
    },
    {
        "question": "Affiche les clients avec leur type, leur nature et leur canal d'acquisition",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, tc.description AS type_client, cn.description AS nature_client, ca.description AS canal, c.telephone, c.email, c.is_active FROM "starlink"."starlink_client" AS c LEFT JOIN "starlink"."starlink_type_client" AS tc ON c.type_client = tc.id LEFT JOIN "starlink"."starlink_client_nature" AS cn ON c.nature_client_id = cn.id LEFT JOIN "starlink"."starlink_canaux" AS ca ON c.referral_source_id = ca.id ORDER BY c.nom LIMIT 100;""",
    },
    {
        "question": "Quels sont les clients de type entreprise ou corporate ?",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, tc.description AS type_client, c.nif, c.telephone, c.email, c.is_active FROM "starlink"."starlink_client" AS c LEFT JOIN "starlink"."starlink_type_client" AS tc ON c.type_client = tc.id WHERE tc.description ILIKE '%Entreprise%' OR tc.description ILIKE '%Corporate%' ORDER BY c.nom LIMIT 100;""",
    },
    {
        "question": "Quels sont les clients particuliers ou individuels ?",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, tc.description AS type_client, c.telephone, c.email, c.is_active FROM "starlink"."starlink_client" AS c LEFT JOIN "starlink"."starlink_type_client" AS tc ON c.type_client = tc.id WHERE tc.description ILIKE '%Particulier%' OR tc.description ILIKE '%Individuel%' ORDER BY c.nom LIMIT 100;""",
    },
    {
        "question": "Liste les clients de nature ONG ou organisation internationale",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, cn.description AS nature_client, c.telephone, c.email, c.is_active FROM "starlink"."starlink_client" AS c LEFT JOIN "starlink"."starlink_client_nature" AS cn ON c.nature_client_id = cn.id WHERE cn.description ILIKE '%ONG%' OR cn.description ILIKE '%Organisation%' ORDER BY c.nom LIMIT 100;""",
    },
    {
        "question": "Liste les clients de nature institution publique ou gouvernementale",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, cn.description AS nature_client, c.telephone, c.email, c.is_active FROM "starlink"."starlink_client" AS c LEFT JOIN "starlink"."starlink_client_nature" AS cn ON c.nature_client_id = cn.id WHERE cn.description ILIKE '%Public%' OR cn.description ILIKE '%Gouvernement%' OR cn.description ILIKE '%Institution%' ORDER BY c.nom LIMIT 100;""",
    },
    {
        "question": "Liste les clients de nature banque ou institution financière",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, cn.description AS nature_client, c.nif, c.telephone, c.email, c.is_active FROM "starlink"."starlink_client" AS c LEFT JOIN "starlink"."starlink_client_nature" AS cn ON c.nature_client_id = cn.id WHERE cn.description ILIKE '%Banque%' OR cn.description ILIKE '%Financ%' ORDER BY c.nom LIMIT 100;""",
    },
    {
        "question": "Quels clients sont venus via le canal recommandation ou bouche à oreille ?",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, ca.description AS canal, c.telephone, c.email FROM "starlink"."starlink_client" AS c LEFT JOIN "starlink"."starlink_canaux" AS ca ON c.referral_source_id = ca.id WHERE ca.description ILIKE '%Recommandation%' OR ca.description ILIKE '%Bouche%' ORDER BY c.nom LIMIT 100;""",
    },
    {
        "question": "Quels clients ont été acquis via les réseaux sociaux ?",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, ca.description AS canal, c.telephone, c.email FROM "starlink"."starlink_client" AS c LEFT JOIN "starlink"."starlink_canaux" AS ca ON c.referral_source_id = ca.id WHERE ca.description ILIKE '%Social%' OR ca.description ILIKE '%Réseau%' OR ca.description ILIKE '%Facebook%' OR ca.description ILIKE '%LinkedIn%' ORDER BY c.nom LIMIT 100;""",
    },
    {
        "question": "Quels clients ont été acquis par prospection commerciale directe ?",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, ca.description AS canal, c.telephone, c.email FROM "starlink"."starlink_client" AS c LEFT JOIN "starlink"."starlink_canaux" AS ca ON c.referral_source_id = ca.id WHERE ca.description ILIKE '%Direct%' OR ca.description ILIKE '%Prospection%' OR ca.description ILIKE '%Commercial%' ORDER BY c.nom LIMIT 100;""",
    },

    # --- 6. NOMBRE D'ABONNEMENTS PAR CLIENT (nombre_abo) ---
    {
        "question": "Quels clients ont plusieurs abonnements ?",
        "sql": """SELECT id, code, code_new, nom, telephone, email, nombre_abo, is_active FROM "starlink"."starlink_client" WHERE COALESCE(nombre_abo, 0) > 1 ORDER BY nombre_abo DESC, nom LIMIT 100;""",
    },
    {
        "question": "Quels sont les 10 clients ayant le plus grand nombre d'abonnements ?",
        "sql": """SELECT id, code, code_new, nom, telephone, email, nombre_abo, is_active FROM "starlink"."starlink_client" WHERE COALESCE(nombre_abo, 0) > 0 ORDER BY nombre_abo DESC, nom LIMIT 10;""",
    },
    {
        "question": "Combien d'abonnements possède le client CLI-ISP-MBX-00134 ?",
        "sql": """SELECT id, code, code_new, nom, nombre_abo, is_active FROM "starlink"."starlink_client" WHERE code ILIKE '%CLI-ISP-MBX-00134%' OR code_new ILIKE '%CLI-ISP-MBX-00134%';""",
    },
    {
        "question": "Combien d'abonnements possède le client UNICEF/GAVI ?",
        "sql": """SELECT id, code, code_new, nom, nombre_abo, is_active FROM "starlink"."starlink_client" WHERE nom ILIKE '%UNICEF/GAVI%';""",
    },
    {
        "question": "Quels clients ont au moins 5 abonnements ?",
        "sql": """SELECT id, code, code_new, nom, telephone, email, nombre_abo, is_active FROM "starlink"."starlink_client" WHERE COALESCE(nombre_abo, 0) >= 5 ORDER BY nombre_abo DESC, nom LIMIT 100;""",
    },
    {
        "question": "Quels clients ont un seul abonnement ?",
        "sql": """SELECT id, code, code_new, nom, telephone, email, nombre_abo, is_active FROM "starlink"."starlink_client" WHERE COALESCE(nombre_abo, 0) = 1 ORDER BY nom LIMIT 100;""",
    },
    {
        "question": "Quels clients n'ont aucun abonnement enregistré ?",
        "sql": """SELECT id, code, code_new, nom, telephone, email, COALESCE(nombre_abo, 0) AS nombre_abo, is_active FROM "starlink"."starlink_client" WHERE COALESCE(nombre_abo, 0) = 0 ORDER BY nom LIMIT 100;""",
    },
    {
        "question": "Quel est le nombre total d'abonnements cumulés sur tous les clients ?",
        "sql": """SELECT COALESCE(SUM(nombre_abo), 0) AS total_abonnements_clients FROM "starlink"."starlink_client";""",
    },
    {
        "question": "Quelle est la moyenne d'abonnements par client actif ?",
        "sql": """SELECT COUNT(*) AS clients_actifs, COALESCE(SUM(nombre_abo), 0) AS total_abonnements, ROUND(AVG(COALESCE(nombre_abo, 0)), 2) AS moyenne_abonnements_par_client FROM "starlink"."starlink_client" WHERE is_active = TRUE;""",
    },

    # --- 7. STATISTIQUES & AGRÉGATIONS PAR CATÉGORIE ET GÉOGRAPHIE ---
    {
        "question": "Combien de clients avons-nous par nature de client ?",
        "sql": """SELECT COALESCE(cn.description, 'Non défini') AS nature_client, COUNT(c.id) AS nombre_clients FROM "starlink"."starlink_client" AS c LEFT JOIN "starlink"."starlink_client_nature" AS cn ON c.nature_client_id = cn.id GROUP BY cn.id, cn.description ORDER BY nombre_clients DESC;""",
    },
    {
        "question": "Combien de clients avons-nous par type de client ?",
        "sql": """SELECT COALESCE(tc.description, 'Non défini') AS type_client, COUNT(c.id) AS nombre_clients FROM "starlink"."starlink_client" AS c LEFT JOIN "starlink"."starlink_type_client" AS tc ON c.type_client = tc.id GROUP BY tc.id, tc.description ORDER BY nombre_clients DESC;""",
    },
    {
        "question": "Combien de clients avons-nous par canal d'acquisition ?",
        "sql": """SELECT COALESCE(ca.description, 'Non défini') AS canal, COUNT(c.id) AS nombre_clients FROM "starlink"."starlink_client" AS c LEFT JOIN "starlink"."starlink_canaux" AS ca ON c.referral_source_id = ca.id GROUP BY ca.id, ca.description ORDER BY nombre_clients DESC;""",
    },
    {
        "question": "Combien de clients avons-nous par province ?",
        "sql": """SELECT COALESCE(p."PROVINCE_NAME", 'Non défini') AS province, COUNT(c.id) AS nombre_clients FROM "starlink"."starlink_client" AS c LEFT JOIN "public"."syst_provinces" AS p ON c.province_id = p."PROVINCE_ID" GROUP BY p."PROVINCE_ID", p."PROVINCE_NAME" ORDER BY nombre_clients DESC;""",
    },
    {
        "question": "Combien de clients avons-nous par commune ?",
        "sql": """SELECT COALESCE(p."PROVINCE_NAME", 'Non défini') AS province, COALESCE(co."COMMUNE_NAME", 'Non défini') AS commune, COUNT(c.id) AS nombre_clients FROM "starlink"."starlink_client" AS c LEFT JOIN "public"."syst_provinces" AS p ON c.province_id = p."PROVINCE_ID" LEFT JOIN "public"."syst_communes" AS co ON c.commune_id = co."COMMUNE_ID" GROUP BY p."PROVINCE_NAME", co."COMMUNE_ID", co."COMMUNE_NAME" ORDER BY nombre_clients DESC;""",
    },
    {
        "question": "Combien de clients avons-nous par zone à Bujumbura ?",
        "sql": """SELECT COALESCE(co."COMMUNE_NAME", 'Non défini') AS commune, COALESCE(z."ZONE_NAME", 'Non défini') AS zone, COUNT(c.id) AS nombre_clients FROM "starlink"."starlink_client" AS c LEFT JOIN "public"."syst_provinces" AS p ON c.province_id = p."PROVINCE_ID" LEFT JOIN "public"."syst_communes" AS co ON c.commune_id = co."COMMUNE_ID" LEFT JOIN "public"."syst_zones" AS z ON c.zone_id = z."ZONE_ID" WHERE p."PROVINCE_NAME" ILIKE '%Bujumbura%' GROUP BY co."COMMUNE_NAME", z."ZONE_ID", z."ZONE_NAME" ORDER BY nombre_clients DESC;""",
    },
    {
        "question": "Répartition des clients actifs par province",
        "sql": """SELECT COALESCE(p."PROVINCE_NAME", 'Non défini') AS province, COUNT(c.id) AS clients_actifs FROM "starlink"."starlink_client" AS c LEFT JOIN "public"."syst_provinces" AS p ON c.province_id = p."PROVINCE_ID" WHERE c.is_active = TRUE GROUP BY p."PROVINCE_ID", p."PROVINCE_NAME" ORDER BY clients_actifs DESC;""",
    },
    {
        "question": "Répartition des clients actifs par type de client",
        "sql": """SELECT COALESCE(tc.description, 'Non défini') AS type_client, COUNT(c.id) AS clients_actifs FROM "starlink"."starlink_client" AS c LEFT JOIN "starlink"."starlink_type_client" AS tc ON c.type_client = tc.id WHERE c.is_active = TRUE GROUP BY tc.id, tc.description ORDER BY clients_actifs DESC;""",
    },
    {
        "question": "Répartition des clients actifs par nature de client",
        "sql": """SELECT COALESCE(cn.description, 'Non défini') AS nature_client, COUNT(c.id) AS clients_actifs FROM "starlink"."starlink_client" AS c LEFT JOIN "starlink"."starlink_client_nature" AS cn ON c.nature_client_id = cn.id WHERE c.is_active = TRUE GROUP BY cn.id, cn.description ORDER BY clients_actifs DESC;""",
    },
    {
        "question": "Nombre d'abonnements cumulés par type de client",
        "sql": """SELECT COALESCE(tc.description, 'Non défini') AS type_client, COUNT(c.id) AS nombre_clients, COALESCE(SUM(c.nombre_abo), 0) AS total_abonnements FROM "starlink"."starlink_client" AS c LEFT JOIN "starlink"."starlink_type_client" AS tc ON c.type_client = tc.id GROUP BY tc.id, tc.description ORDER BY total_abonnements DESC;""",
    },
    {
        "question": "Nombre d'abonnements cumulés par nature de client",
        "sql": """SELECT COALESCE(cn.description, 'Non défini') AS nature_client, COUNT(c.id) AS nombre_clients, COALESCE(SUM(c.nombre_abo), 0) AS total_abonnements FROM "starlink"."starlink_client" AS c LEFT JOIN "starlink"."starlink_client_nature" AS cn ON c.nature_client_id = cn.id GROUP BY cn.id, cn.description ORDER BY total_abonnements DESC;""",
    },
    {
        "question": "Nombre d'abonnements cumulés par province",
        "sql": """SELECT COALESCE(p."PROVINCE_NAME", 'Non défini') AS province, COUNT(c.id) AS nombre_clients, COALESCE(SUM(c.nombre_abo), 0) AS total_abonnements FROM "starlink"."starlink_client" AS c LEFT JOIN "public"."syst_provinces" AS p ON c.province_id = p."PROVINCE_ID" GROUP BY p."PROVINCE_ID", p."PROVINCE_NAME" ORDER BY total_abonnements DESC;""",
    },
    {
        "question": "Quelles sont les 5 provinces avec le plus de clients ?",
        "sql": """SELECT COALESCE(p."PROVINCE_NAME", 'Non défini') AS province, COUNT(c.id) AS nombre_clients FROM "starlink"."starlink_client" AS c LEFT JOIN "public"."syst_provinces" AS p ON c.province_id = p."PROVINCE_ID" GROUP BY p."PROVINCE_ID", p."PROVINCE_NAME" ORDER BY nombre_clients DESC LIMIT 5;""",
    },
    {
        "question": "Quelles provinces n'ont aucun client Starlink ?",
        "sql": """SELECT p."PROVINCE_NAME" AS province FROM "public"."syst_provinces" AS p LEFT JOIN "starlink"."starlink_client" AS c ON c.province_id = p."PROVINCE_ID" WHERE c.id IS NULL ORDER BY p."PROVINCE_NAME";""",
    },

    # --- 8. QUALITÉ DES DONNÉES & CHAMPS MANQUANTS (AUDIT FICHES CLIENTS) ---
    {
        "question": "Quels clients n'ont pas de numéro de téléphone renseigné ?",
        "sql": """SELECT id, code, code_new, nom, email, is_active FROM "starlink"."starlink_client" WHERE telephone IS NULL OR TRIM(telephone) = '' ORDER BY nom LIMIT 100;""",
    },
    {
        "question": "Quels clients n'ont pas d'adresse email renseignée ?",
        "sql": """SELECT id, code, code_new, nom, telephone, is_active FROM "starlink"."starlink_client" WHERE email IS NULL OR TRIM(email) = '' ORDER BY nom LIMIT 100;""",
    },
    {
        "question": "Quels clients n'ont pas de NIF enregistré ?",
        "sql": """SELECT id, code, code_new, nom, telephone, email, is_active FROM "starlink"."starlink_client" WHERE nif IS NULL OR TRIM(nif) = '' ORDER BY nom LIMIT 100;""",
    },
    {
        "question": "Quels clients ont un NIF renseigné ?",
        "sql": """SELECT id, code, code_new, nom, nif, telephone, email, is_active FROM "starlink"."starlink_client" WHERE nif IS NOT NULL AND TRIM(nif) <> '' ORDER BY nom LIMIT 100;""",
    },
    {
        "question": "Quels clients n'ont pas d'adresse physique renseignée ?",
        "sql": """SELECT id, code, code_new, nom, telephone, email, is_active FROM "starlink"."starlink_client" WHERE adresse IS NULL OR TRIM(adresse) = '' ORDER BY nom LIMIT 100;""",
    },
    {
        "question": "Quels clients n'ont pas de province renseignée ?",
        "sql": """SELECT id, code, code_new, nom, adresse, telephone, is_active FROM "starlink"."starlink_client" WHERE province_id IS NULL ORDER BY nom LIMIT 100;""",
    },
    {
        "question": "Quels clients n'ont pas de commune renseignée ?",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, p."PROVINCE_NAME" AS province, c.adresse FROM "starlink"."starlink_client" AS c LEFT JOIN "public"."syst_provinces" AS p ON c.province_id = p."PROVINCE_ID" WHERE c.commune_id IS NULL ORDER BY c.nom LIMIT 100;""",
    },
    {
        "question": "Quels clients n'ont pas de personne de contact définie ?",
        "sql": """SELECT id, code, code_new, nom, telephone, email, is_active FROM "starlink"."starlink_client" WHERE personne_contact IS NULL OR TRIM(personne_contact) = '' ORDER BY nom LIMIT 100;""",
    },
    {
        "question": "Quels clients n'ont pas de personne de référence définie ?",
        "sql": """SELECT id, code, code_new, nom, telephone, email, is_active FROM "starlink"."starlink_client" WHERE reference_nom IS NULL OR TRIM(reference_nom) = '' ORDER BY nom LIMIT 100;""",
    },
    {
        "question": "Quels clients n'ont ni type ni nature de client renseignés ?",
        "sql": """SELECT id, code, code_new, nom, telephone, email, is_active FROM "starlink"."starlink_client" WHERE type_client IS NULL AND nature_client_id IS NULL ORDER BY nom LIMIT 100;""",
    },
    {
        "question": "Quels clients n'ont pas de canal d'acquisition renseigné ?",
        "sql": """SELECT id, code, code_new, nom, telephone, email, is_active FROM "starlink"."starlink_client" WHERE referral_source_id IS NULL ORDER BY nom LIMIT 100;""",
    },
    {
        "question": "Y a-t-il des clients enregistrés en doublon avec le même nom ?",
        "sql": """SELECT LOWER(TRIM(nom)) AS nom_normalise, COUNT(*) AS occurrences, STRING_AGG(COALESCE(code_new, code, id::text), ', ') AS codes_clients FROM "starlink"."starlink_client" WHERE nom IS NOT NULL AND TRIM(nom) <> '' GROUP BY LOWER(TRIM(nom)) HAVING COUNT(*) > 1 ORDER BY occurrences DESC;""",
    },
    {
        "question": "Y a-t-il des clients partageant le même NIF ?",
        "sql": """SELECT TRIM(nif) AS nif, COUNT(*) AS occurrences, STRING_AGG(nom, ' | ') AS noms_clients FROM "starlink"."starlink_client" WHERE nif IS NOT NULL AND TRIM(nif) <> '' GROUP BY TRIM(nif) HAVING COUNT(*) > 1 ORDER BY occurrences DESC;""",
    },
    {
        "question": "Y a-t-il des clients partageant le même numéro de téléphone ?",
        "sql": """SELECT TRIM(telephone) AS telephone, COUNT(*) AS occurrences, STRING_AGG(nom, ' | ') AS noms_clients FROM "starlink"."starlink_client" WHERE telephone IS NOT NULL AND TRIM(telephone) <> '' GROUP BY TRIM(telephone) HAVING COUNT(*) > 1 ORDER BY occurrences DESC;""",
    },

    # --- 9. RECHERCHES CROISÉES (GÉOGRAPHIE + STATUT + TYPE + ABONNEMENTS) ---
    {
        "question": "Quels sont les clients actifs dans la province de Bujumbura ?",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, c.telephone, c.email, co."COMMUNE_NAME" AS commune, c.nombre_abo FROM "starlink"."starlink_client" AS c LEFT JOIN "public"."syst_provinces" AS p ON c.province_id = p."PROVINCE_ID" LEFT JOIN "public"."syst_communes" AS co ON c.commune_id = co."COMMUNE_ID" WHERE c.is_active = TRUE AND p."PROVINCE_NAME" ILIKE '%Bujumbura%' ORDER BY c.nom LIMIT 100;""",
    },
    {
        "question": "Quels sont les clients inactifs dans la province de Bujumbura ?",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, c.telephone, c.email, co."COMMUNE_NAME" AS commune FROM "starlink"."starlink_client" AS c LEFT JOIN "public"."syst_provinces" AS p ON c.province_id = p."PROVINCE_ID" LEFT JOIN "public"."syst_communes" AS co ON c.commune_id = co."COMMUNE_ID" WHERE c.is_active = FALSE AND p."PROVINCE_NAME" ILIKE '%Bujumbura%' ORDER BY c.nom LIMIT 100;""",
    },
    {
        "question": "Quels sont les clients entreprises actifs ?",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, tc.description AS type_client, c.nif, c.telephone, c.email, c.nombre_abo FROM "starlink"."starlink_client" AS c LEFT JOIN "starlink"."starlink_type_client" AS tc ON c.type_client = tc.id WHERE c.is_active = TRUE AND (tc.description ILIKE '%Entreprise%' OR tc.description ILIKE '%Corporate%') ORDER BY c.nom LIMIT 100;""",
    },
    {
        "question": "Quels sont les clients ONG actifs à Bujumbura ?",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, cn.description AS nature_client, c.telephone, c.email, c.nombre_abo FROM "starlink"."starlink_client" AS c LEFT JOIN "starlink"."starlink_client_nature" AS cn ON c.nature_client_id = cn.id LEFT JOIN "public"."syst_provinces" AS p ON c.province_id = p."PROVINCE_ID" WHERE c.is_active = TRUE AND (cn.description ILIKE '%ONG%' OR cn.description ILIKE '%Organisation%') AND p."PROVINCE_NAME" ILIKE '%Bujumbura%' ORDER BY c.nom LIMIT 100;""",
    },
    {
        "question": "Quels clients actifs ont plusieurs abonnements ?",
        "sql": """SELECT id, code, code_new, nom, telephone, email, nombre_abo FROM "starlink"."starlink_client" WHERE is_active = TRUE AND COALESCE(nombre_abo, 0) > 1 ORDER BY nombre_abo DESC, nom LIMIT 100;""",
    },
    {
        "question": "Quels clients inactifs avaient plusieurs abonnements ?",
        "sql": """SELECT id, code, code_new, nom, telephone, email, nombre_abo FROM "starlink"."starlink_client" WHERE is_active = FALSE AND COALESCE(nombre_abo, 0) > 1 ORDER BY nombre_abo DESC, nom LIMIT 100;""",
    },
    {
        "question": "Quels clients situés à Gitega ont plusieurs abonnements ?",
        "sql": """SELECT c.id, c.code, c.code_new, c.nom, c.telephone, c.nombre_abo, p."PROVINCE_NAME" AS province FROM "starlink"."starlink_client" AS c LEFT JOIN "public"."syst_provinces" AS p ON c.province_id = p."PROVINCE_ID" WHERE p."PROVINCE_NAME" ILIKE '%Gitega%' AND COALESCE(c.nombre_abo, 0) > 1 ORDER BY c.nombre_abo DESC, c.nom LIMIT 100;""",
    },
    {
        "question": "Affiche les coordonnées complètes de tous les clients multi-abonnements",
        "sql": """SELECT c.code, c.code_new, c.nom, c.telephone, c.email, c.personne_contact, c.reference_nom, c.reference_telephone, p."PROVINCE_NAME" AS province, c.nombre_abo FROM "starlink"."starlink_client" AS c LEFT JOIN "public"."syst_provinces" AS p ON c.province_id = p."PROVINCE_ID" WHERE COALESCE(c.nombre_abo, 0) > 1 ORDER BY c.nombre_abo DESC, c.nom LIMIT 100;""",
    },
    {
        "question": "Combien de clients avons-nous par province et par statut actif/inactif ?",
        "sql": """SELECT COALESCE(p."PROVINCE_NAME", 'Non défini') AS province, COUNT(*) FILTER (WHERE c.is_active = TRUE) AS actifs, COUNT(*) FILTER (WHERE c.is_active = FALSE) AS inactifs, COUNT(c.id) AS total FROM "starlink"."starlink_client" AS c LEFT JOIN "public"."syst_provinces" AS p ON c.province_id = p."PROVINCE_ID" GROUP BY p."PROVINCE_ID", p."PROVINCE_NAME" ORDER BY total DESC;""",
    },
    {
        "question": "Combien de clients avons-nous par type et par nature ?",
        "sql": """SELECT COALESCE(tc.description, 'Non défini') AS type_client, COALESCE(cn.description, 'Non défini') AS nature_client, COUNT(c.id) AS nombre_clients FROM "starlink"."starlink_client" AS c LEFT JOIN "starlink"."starlink_type_client" AS tc ON c.type_client = tc.id LEFT JOIN "starlink"."starlink_client_nature" AS cn ON c.nature_client_id = cn.id GROUP BY tc.description, cn.description ORDER BY nombre_clients DESC;""",
    },
    {
        "question": "Donne le résumé global du portefeuille clients Starlink",
        "sql": """SELECT COUNT(*) AS total_clients, COUNT(*) FILTER (WHERE is_active = TRUE) AS clients_actifs, COUNT(*) FILTER (WHERE is_active = FALSE) AS clients_inactifs, COUNT(*) FILTER (WHERE COALESCE(nombre_abo, 0) > 1) AS clients_multi_abonnements, COALESCE(SUM(nombre_abo), 0) AS total_abonnements FROM "starlink"."starlink_client";""",
    },
    {
        "question": "Quels sont les clients actifs sans aucun abonnement ?",
        "sql": """SELECT id, code, code_new, nom, telephone, email, COALESCE(nombre_abo, 0) AS nombre_abo FROM "starlink"."starlink_client" WHERE is_active = TRUE AND COALESCE(nombre_abo, 0) = 0 ORDER BY nom LIMIT 100;""",
    },
    {
        "question": "Quels sont les clients inactifs qui ont encore un nombre d'abonnements supérieur à 0 ?",
        "sql": """SELECT id, code, code_new, nom, telephone, email, nombre_abo FROM "starlink"."starlink_client" WHERE is_active = FALSE AND COALESCE(nombre_abo, 0) > 0 ORDER BY nombre_abo DESC, nom LIMIT 100;""",
    },
]
