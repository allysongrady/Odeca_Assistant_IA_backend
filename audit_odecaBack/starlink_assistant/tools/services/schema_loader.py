from django.db import connection


DOMAIN_TABLES = {
    "facture": frozenset({
        "starlink_abonnement_paiement",
        "cafe_site",
        "starlink_client",
        "starlink_client_kit_abonnement",
        "starlink_echeance",
        "starlink_autre_frais",
        "starlink_extension_materiels",
        "starlink_facture",
        "starlink_facture_abonnement",
        "starlink_facture_accessoire",
        "starlink_facture_autre_frais",
        "starlink_facture_extension",
        "starlink_facture_kit",
        "starlink_facture_statut",
        "starlink_facture_type",
        "starlink_historique_paiement",
        "starlink_proforma_abonnement",
        "starlink_proforma_accessoire",
        "starlink_proforma_autre_frais",
        "starlink_proforma_client",
        "starlink_proforma_extension",
        "starlink_proforma_kit",
        "starlink_recouvrement",
        "starlink_statut_validation_paiement",
        "starlink_type_abonnement",
        "starlink_type_client",
        "starlink_type_kit",
        "starlink_type_recouvrement",
        "syst_collines",
        "syst_communes",
        "syst_provinces",
        "syst_zones",
    }),
    "clients": frozenset({
        "starlink_action",
        "starlink_canaux",
        "starlink_client",
        "starlink_client_nature",
        "starlink_contact_sens",
        "starlink_conversion_prospect",
        "starlink_declaration",
        "starlink_declaration_categorie",
        "starlink_declaration_historique",
        "starlink_declaration_images",
        "starlink_declaration_reponse",
        "starlink_declaration_service",
        "starlink_declaration_sites",
        "starlink_declaration_statut",
        "starlink_declaration_type",
        "starlink_support_appel_canal",
        "starlink_support_client_request",
        "starlink_support_client_request_detail",
        "starlink_support_status",
        "starlink_support_sujet_demande",
        "starlink_type_canal",
        "starlink_type_client",
        "syst_collines",
        "syst_communes",
        "syst_provinces",
        "syst_zones",
    }),
    "stock": frozenset({
        "stock",
        "mouvement_stock",
    }),
    "installations": frozenset({
        "starlink_client",
        "starlink_client_kit_abonnement",
        "starlink_installation",
        "starlink_installation_equipement",
        "starlink_installation_equipement_kit",
        "starlink_installation_image_kit",
        "starlink_installation_json",
        "starlink_installation_niveau_signal",
        "starlink_installation_raison_instalation_partielle",
        "starlink_installation_raison_migration",
        "starlink_installation_raisons_insta_partielle",
        "starlink_installation_secteur_activite",
        "starlink_installation_technicien",
        "starlink_installation_validation",
        "starlink_installation_validation_kit",
        "starlink_survey_emplacement_kit",
    }),
    "support_tickets": frozenset({
        "starlink_action",
        "starlink_canaux",
        "starlink_client",
        "starlink_contact_sens",
        "starlink_declaration",
        "starlink_declaration_categorie",
        "starlink_declaration_historique",
        "starlink_declaration_images",
        "starlink_declaration_reponse",
        "starlink_declaration_service",
        "starlink_declaration_sites",
        "starlink_declaration_statut",
        "starlink_declaration_type",
        "starlink_notification_tickets",
        "starlink_support_appel_canal",
        "starlink_support_client_request",
        "starlink_support_client_request_detail",
        "starlink_support_status",
        "starlink_support_sujet_demande",
        "starlink_ticket_activite_impactee",
        "starlink_ticket_but_intervention",
        "starlink_ticket_categorie",
        "starlink_ticket_contrainte_intervention",
        "starlink_ticket_demande_concerne",
        "starlink_ticket_impact_activite",
        "starlink_ticket_incident_nature",
        "starlink_ticket_motif_recharge",
        "starlink_ticket_objet_reclamation",
        "starlink_ticket_priorite",
        "starlink_ticket_reponse_souhaitee",
        "starlink_ticket_sujet_information",
        "starlink_ticket_type_demande_package",
        "starlink_ticket_type_intervention",
        "starlink_ticket_type_probleme",
        "starlink_ticket_type_reponse_attendu",
        "starlink_ticket_verification_client",
        "starlink_ticket_zone_impactee",
        "starlink_type_canal",
    }),
    "kits_abonnements": frozenset({
        "starlink_abonnement_paiement",
        "starlink_client",
        "starlink_client_kit_abonnement",
        "starlink_contrat_kits",
        "starlink_echeance",
        "starlink_facture_abonnement",
        "starlink_facture_kit",
        "starlink_kit_contenu_box",
        "starlink_proforma_abonnement",
        "starlink_proforma_kit",
        "starlink_type_abonnement",
        "starlink_type_kit",
    }),
    "nyakiriza": frozenset({
        "affectations_agents",
        "agents",
        "agents_competences",
        "bailleur",
        "commande",
        "commune",
        "competences",
        "controle_catalogue",
        "controle_reponse",
        "devises",
        "district",
        "district_sanitaire",
        "enrolements_agents",
        "entrepots",
        "equipements",
        "equipes",
        "fiche_acceptation",
        "fiche_installateur",
        "fonctions",
        "fournisseur",
        "installateur",
        "installation",
        "installation_kit_starlink_json",
        "journal_audit",
        "logistique_chauffeur",
        "logistique_vehicule",
        "mesure_fonctionnement",
        "mission_equipements_transportes",
        "mission_logistique",
        "mouvement_stock",
        "photo_acceptation",
        "photo_catalogue",
        "province",
        "ref_conformite",
        "ref_decision_acceptation",
        "signature_acceptation",
        "signature_catalogue",
        "site",
        "site_reference",
        "site_status",
        "site_type",
        "sites",
        "source_energie",
        "statut_commande",
        "statut_equipement",
        "statut_projet",
        "stock",
        "synchronisation_odk",
        "type_bailleur",
        "type_equipement",
        "type_mouvement",
        "v_completude_fiche",
        "v_fiche_resume",
    }),
}

DOMAIN_SCHEMAS = {
    "facture": ("starlink", "public"),
    "clients": ("starlink", "public"),
    "stock": ("nyakiriza",),
    "installations": ("starlink", "public"),
    "kits_abonnements": ("starlink", "public"),
    "support_tickets": ("starlink", "public"),
    "nyakiriza": ("nyakiriza",),
}


def get_database_schema(domain: str) -> list[str]:
    try:
        table_names = sorted(DOMAIN_TABLES[domain])
    except KeyError as exc:
        raise ValueError(f"Domaine Vanna inconnu : {domain}") from exc

    placeholders = ", ".join(["%s"] * len(table_names))
    schemas = list(DOMAIN_SCHEMAS[domain])

    sql = """
        SELECT
            table_schema,
            table_name,
            column_name,
            data_type
        FROM information_schema.columns
                WHERE table_schema = ANY(%s)
          AND table_name IN ({placeholders})
        ORDER BY table_schema, table_name, ordinal_position;
    """.format(placeholders=placeholders)

    with connection.cursor() as cursor:
        cursor.execute(sql, [schemas, *table_names])
        columns_desc = [col[0] for col in cursor.description]

        rows = [
            dict(zip(columns_desc, row))
            for row in cursor.fetchall()
        ]

        foreign_keys_sql = """
                SELECT
                        source_ns.nspname AS table_schema,
                        source_rel.relname AS table_name,
                        source_att.attname AS column_name,
                        target_ns.nspname AS foreign_table_schema,
                        target_rel.relname AS foreign_table_name,
                        target_att.attname AS foreign_column_name
                FROM pg_constraint AS constraint_row
                JOIN pg_class AS source_rel
                    ON source_rel.oid = constraint_row.conrelid
                JOIN pg_namespace AS source_ns
                    ON source_ns.oid = source_rel.relnamespace
                JOIN pg_class AS target_rel
                    ON target_rel.oid = constraint_row.confrelid
                JOIN pg_namespace AS target_ns
                    ON target_ns.oid = target_rel.relnamespace
                JOIN LATERAL unnest(constraint_row.conkey) WITH ORDINALITY
                    AS source_key(attnum, position) ON TRUE
                JOIN pg_attribute AS source_att
                    ON source_att.attrelid = source_rel.oid
                    AND source_att.attnum = source_key.attnum
                JOIN LATERAL unnest(constraint_row.confkey) WITH ORDINALITY
                    AS target_key(attnum, position)
                    ON target_key.position = source_key.position
                JOIN pg_attribute AS target_att
                    ON target_att.attrelid = target_rel.oid
                    AND target_att.attnum = target_key.attnum
                WHERE constraint_row.contype = 'f'
                    AND source_ns.nspname = ANY(%s)
                    AND target_ns.nspname = ANY(%s)
                    AND source_rel.relname = ANY(%s)
                    AND target_rel.relname = ANY(%s)
                ORDER BY source_ns.nspname, source_rel.relname, source_key.position;
    """
        
        cursor.execute(
            foreign_keys_sql,
            [schemas, schemas, table_names, table_names],
        )
        foreign_key_rows = cursor.fetchall()

    schema = {}

    for row in rows:
        table_key = (row["table_schema"], row["table_name"])
        column_name = row["column_name"]
        data_type = row["data_type"]

        if table_key not in schema:
            schema[table_key] = {"columns": [], "foreign_keys": []}

        quoted_column = connection.ops.quote_name(column_name)
        schema[table_key]["columns"].append(f"- {quoted_column} {data_type}")

    for row in foreign_key_rows:
        table_key = (row[0], row[1])
        referenced_key = (row[3], row[4])
        if table_key not in schema or referenced_key not in schema:
            continue

        source_reference = ".".join(
            connection.ops.quote_name(part)
            for part in (row[0], row[1], row[2])
        )
        target_reference = ".".join(
            connection.ops.quote_name(part)
            for part in (row[3], row[4], row[5])
        )
        schema[table_key]["foreign_keys"].append(
            f"- {source_reference} -> {target_reference}"
        )

    schema_parts = []
    for (table_schema, table_name), details in schema.items():
        qualified_table = ".".join(
            connection.ops.quote_name(part)
            for part in (table_schema, table_name)
        )
        parts = [
            f"Table: {qualified_table}",
            "Columns:",
            *details["columns"],
        ]
        if details["foreign_keys"]:
            parts.extend(["Database foreign keys:", *details["foreign_keys"]])
        schema_parts.append("\n".join(parts))

    if not schema_parts:
        raise ValueError(f"Aucune table trouvée pour le domaine Vanna : {domain}")

    return schema_parts