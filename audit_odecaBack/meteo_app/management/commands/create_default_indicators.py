"""
Command pour créer les indicateurs par défaut dans meteo_indicator
"""
from django.core.management.base import BaseCommand
from meteo_app.modules.indicateur.models import MeteoIndicator


class Command(BaseCommand):
    help = 'Crée les indicateurs météo par défaut'

    def handle(self, *args, **options):
        indicators = [
            {'id': 1, 'code': 'RAIN_1H', 'label': 'Pluie 1 heure', 'description': 'Précipitations sur 1 heure'},
            {'id': 2, 'code': 'RAIN_3H', 'label': 'Pluie 3 heures', 'description': 'Précipitations sur 3 heures'},
            {'id': 3, 'code': 'WATER_LEVEL', 'label': 'Niveau d\'eau', 'description': 'Niveau d\'eau de la rivière'},
            {'id': 4, 'code': 'WIND', 'label': 'Vent', 'description': 'Force du vent'},
            {'id': 5, 'code': 'HOUSEHOLDS_AFFECTED', 'label': 'Ménages affectés', 'description': 'Nombre de ménages affectés'},
            {'id': 6, 'code': 'PEOPLE_DISPLACED', 'label': 'Personnes déplacées', 'description': 'Nombre de personnes déplacées'},
            {'id': 7, 'code': 'INJURED', 'label': 'Blessés', 'description': 'Nombre de blessés'},
            {'id': 8, 'code': 'DEATHS', 'label': 'Décès', 'description': 'Nombre de décès'},
            {'id': 9, 'code': 'GENERAL', 'label': 'Observation générale', 'description': 'Observation météo générale'},
        ]

        created_count = 0
        updated_count = 0

        for indicator_data in indicators:
            indicator, created = MeteoIndicator.objects.update_or_create(
                id=indicator_data['id'],
                defaults={
                    'code': indicator_data['code'],
                    'label': indicator_data['label'],
                    'description': indicator_data.get('description', '')
                }
            )
            
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'✓ Créé: {indicator.code} (ID: {indicator.id})')
                )
            else:
                updated_count += 1
                self.stdout.write(
                    self.style.WARNING(f'→ Mis à jour: {indicator.code} (ID: {indicator.id})')
                )

        self.stdout.write(
            self.style.SUCCESS(
                f'\n✓ Terminé: {created_count} créé(s), {updated_count} mis à jour'
            )
        )
