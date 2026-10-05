"""
Migration 0019 — Ajoute la colonne `proforma_client_id` (FK nullable vers
starlink_proforma_client) sur la table starlink.starlink_facture.

Le modèle est managed=False : Django ne gère pas le DDL de ces tables.
On utilise RunSQL pour appliquer l'ALTER TABLE directement en base.

Pas de dépendance vers les migrations précédentes (leurs fichiers .py
n'existent plus — seuls les .pyc sont présents) ; la migration s'exécute
de manière autonome.
"""

from django.db import migrations


class Migration(migrations.Migration):

    dependencies = []   # pas de dépendance — migrations précédentes sans source .py

    operations = [
        migrations.RunSQL(
            sql="""
                ALTER TABLE starlink.starlink_facture
                ADD COLUMN IF NOT EXISTS proforma_client_id INTEGER
                    REFERENCES starlink.starlink_proforma_client(id_proforma_client)
                    ON DELETE SET NULL;
            """,
            reverse_sql="""
                ALTER TABLE starlink.starlink_facture
                DROP COLUMN IF EXISTS proforma_client_id;
            """,
        ),
    ]
