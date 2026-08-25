from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ("starlink_app", "0015_alter_conversion_prospect_type_justificatif"),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[
                migrations.RunSQL(
                    sql=(
                        "ALTER TABLE starlink_facture "
                        "ADD COLUMN IF NOT EXISTS is_integre_obr boolean DEFAULT false;"
                    ),
                    reverse_sql=migrations.RunSQL.noop,
                ),
            ],
            # The legacy starlink_facture table is not tracked in the Django migration state,
            # so we intentionally do not add a state field here. This migration only applies
            # the database schema change needed for the existing table.
            state_operations=[],
        ),
    ]
