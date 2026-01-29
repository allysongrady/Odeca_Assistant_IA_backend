from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import action


class StarlinkUsageViewSet(viewsets.ViewSet):
    """
    ViewSet for Starlink usage operations
    """
    
    def list(self, request):
        """
        List usage statistics
        """
        usage_data = {
            "total_clients": 0,
            "active_subscriptions": 0,
            "monthly_revenue": 0,
            "data_usage": "0 GB"
        }
        
        return Response(usage_data, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['get'])
    def summary(self, request):
        """
        Get usage summary
        """
        summary = {
            "period": "current_month",
            "statistics": {
                "new_clients": 0,
                "active_clients": 0,
                "total_revenue": 0
            }
        }
        
        return Response(summary, status=status.HTTP_200_OK)
