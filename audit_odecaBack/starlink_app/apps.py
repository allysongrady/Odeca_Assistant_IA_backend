from django.apps import AppConfig


class StarlinkAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'starlink_app'

    def ready(self):
        """Importe les signaux lors du démarrage de l'application."""
        # Import des signaux pour l'historique des paiements
        import starlink_app.modules.starlink_historique_paiement.signals

        # Import des signaux pour l'audit logging
        import starlink_app.signals.audit_signals
