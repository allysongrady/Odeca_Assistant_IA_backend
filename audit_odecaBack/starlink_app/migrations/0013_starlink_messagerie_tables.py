# Generated manually for starlink_messagerie tables

from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('starlink_app', '0012_starlink_survey_emplacement_kit_and_more'),
    ]

    operations = [
        # Migration factice - les tables existent déjà en base
        migrations.RunSQL(
            "SELECT 1;",  # Ne fait rien, les tables existent déjà
            reverse_sql="SELECT 1;"
        ),
    ]