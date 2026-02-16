"""
    Author: Generated
    description: Configuration de l'application meteo_indicator_measure
    Date: 2026-02-15
"""
from django.apps import AppConfig


class MeteoIndicatorMeasureConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'meteo_app.modules.meteo_indicator_measure'
    verbose_name = 'Mesures Indicateurs Météo'
    
    def ready(self):
        """Importer les signals lors du démarrage de l'application"""
        import meteo_app.modules.meteo_indicator_measure.signals
