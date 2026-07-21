# Generated manually for unmanaged table starlink_conversion_prospect

from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ("starlink_app", "0014_starlink_achivage_type_document_and_more"),
    ]

    operations = [
        migrations.RunSQL(
            sql="""
                ALTER TABLE starlink_conversion_prospect
                ALTER COLUMN type_justificatif TYPE varchar(100)
                USING type_justificatif::varchar(100);
            """,
            reverse_sql=migrations.RunSQL.noop,
        ),
    ]