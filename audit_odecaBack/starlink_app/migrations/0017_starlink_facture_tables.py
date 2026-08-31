# Generated migration - adds only facture child tables

from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ("starlink_app", "0016_starlink_facture_is_integre_obr"),
    ]

    operations = [
        # starlink_facture_kit
        migrations.CreateModel(
            name="starlink_facture_kit",
            fields=[
                ("id_facture_kit", models.AutoField(db_column="id_facture_kit", primary_key=True, serialize=False)),
                ("kit_id", models.IntegerField()),
                ("quantite", models.IntegerField()),
                ("date_insertion", models.DateTimeField(auto_now_add=True, null=True)),
                ("facture_id", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to="starlink_app.starlink_facture")),
            ],
            options={
                "db_table": "starlink_facture_kit",
            },
        ),
        
        # starlink_facture_extension
        migrations.CreateModel(
            name="starlink_facture_extension",
            fields=[
                ("id", models.AutoField(primary_key=True, serialize=False)),
                ("materiel_id", models.IntegerField()),
                ("montant", models.CharField(max_length=255)),
                ("quantite", models.IntegerField()),
                ("facture_id", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to="starlink_app.starlink_facture")),
            ],
            options={
                "db_table": "starlink_facture_extension",
            },
        ),
        
        # starlink_facture_autre_frais
        migrations.CreateModel(
            name="starlink_facture_autre_frais",
            fields=[
                ("id", models.AutoField(primary_key=True, serialize=False)),
                ("autre_frais_id", models.IntegerField()),
                ("montant", models.CharField(max_length=255)),
                ("facture_id", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to="starlink_app.starlink_facture")),
            ],
            options={
                "db_table": "starlink_facture_autre_frais",
            },
        ),
        
        # starlink_facture_accessoire
        migrations.CreateModel(
            name="starlink_facture_accessoire",
            fields=[
                ("id_facture_accessoire", models.AutoField(db_column="id_facture_accessoire", primary_key=True, serialize=False)),
                ("accessoire_id", models.IntegerField()),
                ("quantite", models.IntegerField()),
                ("date_insertion", models.DateTimeField(auto_now_add=True, null=True)),
                ("facture_id", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to="starlink_app.starlink_facture")),
            ],
            options={
                "db_table": "starlink_facture_accessoire",
            },
        ),
        
        # starlink_facture_abonnement
        migrations.CreateModel(
            name="starlink_facture_abonnement",
            fields=[
                ("id_facture_abonnement", models.AutoField(db_column="id_facture_abonnement", primary_key=True, serialize=False)),
                ("abonnement_id", models.IntegerField()),
                ("quantite", models.IntegerField()),
                ("periode", models.IntegerField()),
                ("date_debut", models.DateTimeField(blank=True, null=True)),
                ("date_fin", models.DateTimeField(blank=True, null=True)),
                ("date_insertion", models.DateTimeField(auto_now_add=True, null=True)),
                ("facture_id", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to="starlink_app.starlink_facture")),
            ],
            options={
                "db_table": "starlink_facture_abonnement",
            },
        ),
    ]
