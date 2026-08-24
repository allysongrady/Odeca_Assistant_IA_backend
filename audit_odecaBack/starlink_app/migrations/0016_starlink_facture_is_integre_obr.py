from django.db import migrations, models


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
            state_operations=[
                migrations.AddField(
                    model_name="starlink_facture",
                    name="is_integre_obr",
                    field=models.BooleanField(db_column="is_integre_obr", default=False),
                ),
            ],
        ),
    ]
