"""
API app configuration
"""
from django.apps import AppConfig


class ApiConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'alerte_precoce_ia'
    verbose_name = 'Alert System API'
