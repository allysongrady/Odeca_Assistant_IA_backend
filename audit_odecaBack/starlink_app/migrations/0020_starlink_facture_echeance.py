"""
Migration 0020 — Crée la table starlink.starlink_facture_echeance
(relation M:N entre starlink_facture et starlink_echeance).

Le modèle est managed=False : on utilise RunSQL.
"""
from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ("starlink_app", "0019_starlink_facture_proforma_client"),
    ]

    operations = [
        migrations.RunSQL(
            sql="""
                CREATE TABLE IF NOT EXISTS starlink.starlink_facture_echeance (
                    id          SERIAL PRIMARY KEY,
                    facture_id  INTEGER NOT NULL
                                    REFERENCES starlink.starlink_facture(id)
                                    ON DELETE CASCADE,
                    echeance_id SMALLINT NOT NULL
                                    REFERENCES starlink_echeance(id)
                                    ON DELETE CASCADE,
                    UNIQUE (facture_id, echeance_id)
                );
            """,
            reverse_sql="DROP TABLE IF EXISTS starlink.starlink_facture_echeance;",
        ),
    ]
