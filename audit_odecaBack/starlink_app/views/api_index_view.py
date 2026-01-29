from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


class APIIndexView(APIView):
    """
    API Index view for Starlink app
    """
    
    def get(self, request):
        """
        Get API index information
        """
        api_info = {
            "app": "starlink_app",
            "version": "1.0.0",
            "description": "Starlink management API",
            "endpoints": {
                "clients": "/starlink_client/",
                "subscriptions": "/starlink_client_kit_abonnement/",
                "payments": "/starlink_abonnement_paiement/",
                "echeances": "/starlink_echeance/",
                "notifications": "/starlink_notification/",
                "usage": "/usage/",
                "health": "/health/"
            }
        }
        
        return Response(api_info, status=status.HTTP_200_OK)
