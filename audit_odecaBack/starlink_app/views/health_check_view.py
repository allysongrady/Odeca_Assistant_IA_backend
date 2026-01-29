from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import connection


class StarlinkHealthCheckView(APIView):
    """
    Health check view for Starlink app
    """
    
    def get(self, request):
        """
        Perform health check
        """
        try:
            # Check database connection
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
            
            health_status = {
                "status": "healthy",
                "timestamp": "2024-01-01T00:00:00Z",
                "services": {
                    "database": "connected",
                    "api": "running"
                }
            }
            
            return Response(health_status, status=status.HTTP_200_OK)
            
        except Exception as e:
            return Response({
                "status": "unhealthy",
                "error": str(e)
            }, status=status.HTTP_503_SERVICE_UNAVAILABLE)
