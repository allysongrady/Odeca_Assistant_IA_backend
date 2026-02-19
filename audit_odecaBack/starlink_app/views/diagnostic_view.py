from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.conf import settings
import os

class StarlinkDiagnosticView(APIView):
    """
    Vue de diagnostic pour vérifier la configuration Starlink
    """
    
    def get(self, request):
        """
        Retourne les informations de configuration Starlink
        """
        # Vérifier les variables d'environnement directement
        env_vars = {
            'STARLINK_AUTH_URL': os.getenv('STARLINK_AUTH_URL'),
            'STARLINK_API_BASE': os.getenv('STARLINK_API_BASE'),
            'STARLINK_CLIENT_ID': os.getenv('STARLINK_CLIENT_ID'),
            'STARLINK_CLIENT_SECRET': os.getenv('STARLINK_CLIENT_SECRET'),
        }
        
        # Vérifier les settings Django
        django_settings = {
            'STARLINK_AUTH_URL': getattr(settings, 'STARLINK_AUTH_URL', None),
            'STARLINK_API_BASE': getattr(settings, 'STARLINK_API_BASE', None),
            'STARLINK_CLIENT_ID': getattr(settings, 'STARLINK_CLIENT_ID', None),
            'STARLINK_CLIENT_SECRET': getattr(settings, 'STARLINK_CLIENT_SECRET', None),
        }
        
        # Masquer le secret pour la sécurité
        if env_vars['STARLINK_CLIENT_SECRET']:
            env_vars['STARLINK_CLIENT_SECRET'] = f"{'*' * len(env_vars['STARLINK_CLIENT_SECRET'])} (longueur: {len(env_vars['STARLINK_CLIENT_SECRET'])})"
        
        if django_settings['STARLINK_CLIENT_SECRET']:
            django_settings['STARLINK_CLIENT_SECRET'] = f"{'*' * len(django_settings['STARLINK_CLIENT_SECRET'])} (longueur: {len(django_settings['STARLINK_CLIENT_SECRET'])})"
        
        # Vérifier si toutes les valeurs sont présentes
        env_complete = all([
            env_vars['STARLINK_AUTH_URL'],
            env_vars['STARLINK_API_BASE'],
            env_vars['STARLINK_CLIENT_ID'],
            os.getenv('STARLINK_CLIENT_SECRET')  # Vérifier la vraie valeur
        ])
        
        django_complete = all([
            django_settings['STARLINK_AUTH_URL'],
            django_settings['STARLINK_API_BASE'],
            django_settings['STARLINK_CLIENT_ID'],
            getattr(settings, 'STARLINK_CLIENT_SECRET', None)  # Vérifier la vraie valeur
        ])
        
        return Response({
            'status': 'diagnostic',
            'environment_variables': env_vars,
            'django_settings': django_settings,
            'env_complete': env_complete,
            'django_complete': django_complete,
            'recommendation': 'Toutes les configurations sont présentes' if django_complete else 'Configuration incomplète - vérifiez le fichier .env et settings.py'
        }, status=status.HTTP_200_OK)
