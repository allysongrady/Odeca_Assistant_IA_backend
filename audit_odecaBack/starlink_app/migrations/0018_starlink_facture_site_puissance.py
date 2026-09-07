from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("starlink_app", "0017_starlink_facture_tables"),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[
                migrations.RunSQL(
                    sql="""
                    BEGIN;
                    
                    -- Add all missing columns to starlink_facture
                    ALTER TABLE starlink.starlink_facture
                        ADD COLUMN IF NOT EXISTS site_id character varying(255),
                        ADD COLUMN IF NOT EXISTS code_client character varying(255),
                        ADD COLUMN IF NOT EXISTS nom_client character varying(255),
                        ADD COLUMN IF NOT EXISTS person_contact character varying(255),
                        ADD COLUMN IF NOT EXISTS adresse character varying(255),
                        ADD COLUMN IF NOT EXISTS nif character varying(50),
                        ADD COLUMN IF NOT EXISTS telephone_client character varying(30),
                        ADD COLUMN IF NOT EXISTS email_client character varying(255),
                        ADD COLUMN IF NOT EXISTS is_survey smallint DEFAULT 0,
                        ADD COLUMN IF NOT EXISTS is_installation smallint,
                        ADD COLUMN IF NOT EXISTS is_support smallint,
                        ADD COLUMN IF NOT EXISTS is_ott smallint,
                        ADD COLUMN IF NOT EXISTS is_support_original double precision,
                        ADD COLUMN IF NOT EXISTS has_remise boolean DEFAULT false,
                        ADD COLUMN IF NOT EXISTS remise double precision;
                    
                    -- Add missing column to starlink_facture_extension
                    ALTER TABLE starlink.starlink_facture_extension
                        ADD COLUMN IF NOT EXISTS puissance numeric(12, 2);
                    
                    -- Populate site_id from abonnement
                    UPDATE starlink.starlink_facture facture
                    SET site_id = abonnement.site
                    FROM starlink.starlink_client_kit_abonnement abonnement
                    WHERE facture.abonnement_id = abonnement.id
                      AND facture.site_id IS NULL;
                    
                    COMMIT;
                    """,
                    reverse_sql="""
                    BEGIN;
                    
                    ALTER TABLE starlink.starlink_facture
                        DROP COLUMN IF EXISTS site_id,
                        DROP COLUMN IF EXISTS code_client,
                        DROP COLUMN IF EXISTS nom_client,
                        DROP COLUMN IF EXISTS person_contact,
                        DROP COLUMN IF EXISTS adresse,
                        DROP COLUMN IF EXISTS nif,
                        DROP COLUMN IF EXISTS telephone_client,
                        DROP COLUMN IF EXISTS email_client,
                        DROP COLUMN IF EXISTS is_survey,
                        DROP COLUMN IF EXISTS is_installation,
                        DROP COLUMN IF EXISTS is_support,
                        DROP COLUMN IF EXISTS is_ott,
                        DROP COLUMN IF EXISTS is_support_original,
                        DROP COLUMN IF EXISTS has_remise,
                        DROP COLUMN IF EXISTS remise;
                    
                    ALTER TABLE starlink.starlink_facture_extension
                        DROP COLUMN IF EXISTS puissance;
                    
                    COMMIT;
                    """,
                )
            ],
            state_operations=[
                migrations.AddField(
                    model_name="starlink_facture",
                    name="site_id",
                    field=models.CharField(blank=True, max_length=255, null=True),
                ),
                migrations.AddField(
                    model_name="starlink_facture_extension",
                    name="puissance",
                    field=models.DecimalField(blank=True, decimal_places=2, max_digits=12, null=True),
                ),
                migrations.AddField(
                    model_name="starlink_facture",
                    name="code_client",
                    field=models.CharField(blank=True, max_length=255, null=True),
                ),
                migrations.AddField(
                    model_name="starlink_facture",
                    name="nom_client",
                    field=models.CharField(blank=True, max_length=255, null=True),
                ),
                migrations.AddField(
                    model_name="starlink_facture",
                    name="person_contact",
                    field=models.CharField(blank=True, max_length=255, null=True),
                ),
                migrations.AddField(
                    model_name="starlink_facture",
                    name="adresse",
                    field=models.CharField(blank=True, max_length=255, null=True),
                ),
                migrations.AddField(
                    model_name="starlink_facture",
                    name="nif",
                    field=models.CharField(blank=True, max_length=50, null=True),
                ),
                migrations.AddField(
                    model_name="starlink_facture",
                    name="telephone_client",
                    field=models.CharField(blank=True, max_length=30, null=True),
                ),
                migrations.AddField(
                    model_name="starlink_facture",
                    name="email_client",
                    field=models.CharField(blank=True, max_length=255, null=True),
                ),
                migrations.AddField(
                    model_name="starlink_facture",
                    name="is_survey",
                    field=models.SmallIntegerField(default=0),
                ),
                migrations.AddField(
                    model_name="starlink_facture",
                    name="is_installation",
                    field=models.SmallIntegerField(blank=True, null=True),
                ),
                migrations.AddField(
                    model_name="starlink_facture",
                    name="is_support",
                    field=models.SmallIntegerField(blank=True, null=True),
                ),
                migrations.AddField(
                    model_name="starlink_facture",
                    name="is_ott",
                    field=models.SmallIntegerField(blank=True, null=True),
                ),
                migrations.AddField(
                    model_name="starlink_facture",
                    name="is_support_original",
                    field=models.FloatField(blank=True, null=True),
                ),
                migrations.AddField(
                    model_name="starlink_facture",
                    name="has_remise",
                    field=models.BooleanField(default=False),
                ),
                migrations.AddField(
                    model_name="starlink_facture",
                    name="remise",
                    field=models.FloatField(blank=True, null=True),
                ),
            ],
        ),
    ]