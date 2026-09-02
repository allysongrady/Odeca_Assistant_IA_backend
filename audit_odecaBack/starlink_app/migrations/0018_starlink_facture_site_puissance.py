from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("starlink_app", "0017_starlink_facture_tables"),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[migrations.RunSQL(
            sql="""
                ALTER TABLE starlink.starlink_facture
                    ADD COLUMN IF NOT EXISTS site_id character varying(255);

                ALTER TABLE starlink.starlink_facture_extension
                    ADD COLUMN IF NOT EXISTS puissance numeric(12, 2);

                UPDATE starlink.starlink_facture facture
                SET site_id = abonnement.site
                FROM starlink.starlink_client_kit_abonnement abonnement
                WHERE facture.abonnement_id = abonnement.id
                  AND facture.site_id IS NULL;
            """,
            reverse_sql="""
                ALTER TABLE starlink.starlink_facture
                    DROP COLUMN IF EXISTS site_id;

                ALTER TABLE starlink.starlink_facture_extension
                    DROP COLUMN IF EXISTS puissance;
            """,
            )],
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
            ],
        ),
    ]