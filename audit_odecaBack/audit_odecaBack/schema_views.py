"""
Vues personnalisées pour la génération du schéma OpenAPI
"""
import logging
from django.shortcuts import redirect
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework import status

logger = logging.getLogger(__name__)


class CustomSpectacularAPIView(SpectacularAPIView):
    """Schéma OpenAPI (JSON/YAML). Gestion des erreurs."""

    def _get_schema_response(self, request):
        response = super()._get_schema_response(request)
        response["Content-Disposition"] = "inline"
        return response

    def get(self, request: Request, *args, **kwargs):
        try:
            return super().get(request, *args, **kwargs)
        except Exception as e:
            logger.exception("Erreur lors de la génération du schéma OpenAPI")
            return Response(
                {
                    "detail": "Erreur lors de la génération du schéma.",
                    "error": str(e),
                    "error_type": type(e).__name__,
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class SchemaRedirectToSwaggerView(SpectacularAPIView):
    """
    Sur /schema/ : en navigation navigateur → redirection vers Swagger UI.
    Sinon (ex: Swagger charge le schéma) → retourne le schéma JSON.
    """
    def get(self, request: Request, *args, **kwargs):
        accept = request.META.get("HTTP_ACCEPT", "")
        # Si le client veut du HTML (navigation dans le navigateur), afficher Swagger
        if "text/html" in accept and "application/json" not in accept and "application/vnd.oai.openapi" not in accept:
            # Rediriger vers la page Swagger (remplacer /schema/ par /swagger/)
            base = request.path.rstrip("/").rsplit("/", 1)[0]
            return redirect(f"{base}/swagger/", permanent=False)
        try:
            return super().get(request, *args, **kwargs)
        except Exception as e:
            logger.exception("Erreur lors de la génération du schéma OpenAPI")
            return Response(
                {"detail": "Erreur.", "error": str(e), "error_type": type(e).__name__},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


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