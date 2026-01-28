"""
Vue pour afficher la liste des endpoints disponibles
"""
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from django.urls import reverse
from drf_spectacular.utils import extend_schema


class APIIndexView(APIView):
    """
    Vue pour afficher la liste de tous les endpoints disponibles
    """
    permission_classes = [AllowAny]
    
    @extend_schema(
        summary="Liste des endpoints API disponibles",
        description="Retourne la liste de tous les endpoints disponibles dans l'API",
        responses={
            200: {
                "description": "Liste des endpoints",
                "example": {
                    "message": "API Starlink - Endpoints disponibles",
                    "endpoints": {
                        "starlink_usage": "/starlink/usage/",
                        "documentation": "/api/docs/"
                    }
                }
            }
        },
        tags=['API Index']
    )
    def get(self, request):
        """
        Retourne la liste des endpoints disponibles
        """
        endpoints = {
            "starlink_usage": {
                "url": "/starlink/usage/",
                "method": "GET",
                "description": "Récupérer les données d'utilisation Starlink",
                "parameters": {
                    "acc": "Numéro de compte Starlink (ex: ACC-5232391-32644-9)",
                    "sl": "Numéro de ligne de service (ex: SL-DF-6891068-89947-83)"
                },
                "example": "/starlink/usage/?acc=ACC-5232391-32644-9&sl=SL-DF-6891068-89947-83"
            },
            "api_documentation": {
                "swagger": "/api/docs/",
                "redoc": "/api/redoc/",
                "schema": "/api/schema/"
            },
            "drf_browsable_api": {
                "root": "/",
                "description": "Interface de navigation DRF pour les ViewSets"
            }
        }
        
        return Response({
            "message": "API Starlink - Endpoints disponibles",
            "version": "1.0.0",
            "endpoints": endpoints,
            "status": "operational"
        }, status=status.HTTP_200_OK)