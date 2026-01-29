"""
Vues personnalisées pour la génération du schéma OpenAPI
"""
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView
from drf_spectacular.openapi import AutoSchema
from rest_framework.request import Request


class CustomSpectacularAPIView(SpectacularAPIView):
    """Vue personnalisée pour générer le schéma OpenAPI avec tous les endpoints"""
    
    def get(self, request: Request, *args, **kwargs):
        """Génère le schéma OpenAPI incluant tous les endpoints"""
        return super().get(request, *args, **kwargs)


class CustomSpectacularSwaggerView(SpectacularSwaggerView):
    """Vue Swagger personnalisée"""
    template_name = 'drf_spectacular/swagger_ui.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'AUDIT ODECA API - Documentation'
        return context


class CustomSpectacularRedocView(SpectacularRedocView):
    """Vue Redoc personnalisée"""
    template_name = 'drf_spectacular/redoc.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'AUDIT ODECA API - Documentation'
        return context