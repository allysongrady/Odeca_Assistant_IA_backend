# Migration to ensure all required columns exist in starlink_facture table
# This fixes the issue where migration 0018 may not have properly created all columns

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("starlink_app", "0018_starlink_facture_site_puissance"),
    ]

    operations = [
        # Ensure all columns exist in the database
        migrations.RunSQL(
            sql="""
                -- Add missing columns if they don't exist
                ALTER TABLE starlink.starlink_facture
                    ADD COLUMN IF NOT EXISTS site_id character varying(255),
                    ADD COLUMN IF NOT EXISTS code_client character varying(255),
                    ADD COLUMN IF NOT EXISTS nom_client character varying(255),
                    ADD COLUMN IF NOT EXISTS person_contact character varying(255),
                    ADD COLUMN IF NOT EXISTS adresse character varying(255),
                    ADD COLUMN IF NOT EXISTS nif character varying(50),
                    ADD COLUMN IF NOT EXISTS telephone_client character varying(30),
                    ADD COLUMN IF NOT EXISTS email_client character varying(255),
                    ADD COLUMN IF NOT EXISTS is_survey smallint,
                    ADD COLUMN IF NOT EXISTS is_installation smallint,
                    ADD COLUMN IF NOT EXISTS is_support smallint,
                    ADD COLUMN IF NOT EXISTS is_ott smallint,
                    ADD COLUMN IF NOT EXISTS is_support_original double precision,
                    ADD COLUMN IF NOT EXISTS has_remise boolean,
                    ADD COLUMN IF NOT EXISTS remise double precision;
                
                -- Add missing column to starlink_facture_extension if it doesn't exist
                ALTER TABLE starlink.starlink_facture_extension
                    ADD COLUMN IF NOT EXISTS puissance numeric(12, 2);
            """,
            reverse_sql="""
                -- Reverse operation: drop columns (optional, usually not done for data safety)
                -- Commented out to preserve data
            """,
        ),
    ]
