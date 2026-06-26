import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[
                migrations.RunSQL(
                    sql="""
                    CREATE SCHEMA IF NOT EXISTS nyakiriza;

                    CREATE TABLE IF NOT EXISTS nyakiriza.type_equipement (
                        id SERIAL PRIMARY KEY,
                        code VARCHAR(50) NOT NULL UNIQUE,
                        description VARCHAR(100) NOT NULL
                    );

                    CREATE TABLE IF NOT EXISTS nyakiriza.statut_equipement (
                        id SERIAL PRIMARY KEY,
                        libelle VARCHAR(100) NOT NULL UNIQUE
                    );

                    CREATE TABLE IF NOT EXISTS nyakiriza.equipements (
                        id SERIAL PRIMARY KEY,
                        type_equipement_id INTEGER NOT NULL,
                        numero_serie VARCHAR(100) UNIQUE,
                        device_id VARCHAR(100) UNIQUE,
                        numero_kit VARCHAR(50) UNIQUE,
                        ligne_service VARCHAR(100) UNIQUE,
                        statut_id INTEGER NOT NULL DEFAULT 1,
                        entrepot_id INTEGER,
                        projet_id INTEGER,
                        date_fin_garantie DATE,
                        date_creation TIMESTAMPTZ NOT NULL DEFAULT NOW(),
                        date_modification TIMESTAMPTZ NOT NULL DEFAULT NOW()
                    );
                    """,
                    reverse_sql=migrations.RunSQL.noop,
                ),
            ],
            state_operations=[
                migrations.CreateModel(
                    name="StatutEquipement",
                    fields=[
                        ("id", models.AutoField(primary_key=True, serialize=False)),
                        ("libelle", models.CharField(max_length=100, unique=True)),
                    ],
                    options={
                        "db_table": '"nyakiriza"."statut_equipement"',
                        "managed": False,
                    },
                ),
                migrations.CreateModel(
                    name="TypeEquipement",
                    fields=[
                        ("id", models.AutoField(primary_key=True, serialize=False)),
                        ("code", models.CharField(max_length=50, unique=True)),
                        ("description", models.CharField(max_length=100)),
                    ],
                    options={
                        "db_table": '"nyakiriza"."type_equipement"',
                        "managed": False,
                    },
                ),
                migrations.CreateModel(
                    name="Equipement",
                    fields=[
                        ("id", models.AutoField(primary_key=True, serialize=False)),
                        ("numero_serie", models.CharField(blank=True, max_length=100, null=True, unique=True)),
                        ("device_id", models.CharField(blank=True, max_length=100, null=True, unique=True)),
                        ("numero_kit", models.CharField(blank=True, max_length=50, null=True, unique=True)),
                        ("ligne_service", models.CharField(blank=True, max_length=100, null=True, unique=True)),
                        ("entrepot_id", models.IntegerField(blank=True, null=True)),
                        ("projet_id", models.IntegerField(blank=True, null=True)),
                        ("date_fin_garantie", models.DateField(blank=True, null=True)),
                        ("date_creation", models.DateTimeField(auto_now_add=True)),
                        ("date_modification", models.DateTimeField(auto_now=True)),
                        (
                            "statut",
                            models.ForeignKey(
                                db_column="statut_id",
                                default=1,
                                on_delete=django.db.models.deletion.PROTECT,
                                related_name="equipements",
                                to="nyakiriza_app.statutequipement",
                            ),
                        ),
                        (
                            "type_equipement",
                            models.ForeignKey(
                                db_column="type_equipement_id",
                                on_delete=django.db.models.deletion.PROTECT,
                                related_name="equipements",
                                to="nyakiriza_app.typeequipement",
                            ),
                        ),
                    ],
                    options={
                        "db_table": '"nyakiriza"."equipements"',
                        "managed": False,
                    },
                ),
            ],
        ),
    ]
