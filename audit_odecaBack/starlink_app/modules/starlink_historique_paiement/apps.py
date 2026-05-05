"""Configuration de l'application historique_paiement."""
from django.apps import AppConfig


class StarlinkHistoriquePaiementConfig(AppConfig):
    """Configuration pour le module historique des paiements."""
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'starlink_app.modules.starlink_historique_paiement'
    verbose_name = 'Historique des paiements Starlink'

    def ready(self):
        """Importe les signaux lors du démarrage de l'application."""
        import starlink_app.modules.starlink_historique_paiement.signals
