import os
from django.apps import AppConfig


class StarlinkAssistantConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "starlink_assistant"
    verbose_name = "Starlink Assistant"

    def ready(self):
        if os.environ.get("RUN_MAIN") == "true" or os.environ.get("RUN_MAIN") is None:
            from . import scheduler
            scheduler.start()