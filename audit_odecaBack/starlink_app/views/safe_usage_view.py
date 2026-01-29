from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


class SafeStarlinkUsageView(APIView):
    """
    Safe Starlink usage view with error handling
    """
    
    def get(self, request):
        """
        Get safe usage data
        """
        try:
            safe_data = {
                "status": "success",
                "data": {
                    "message": "Safe usage endpoint working",
                    "timestamp": "2024-01-01T00:00:00Z"
                }
            }
            
            return Response(safe_data, status=status.HTTP_200_OK)
            
        except Exception as e:
            return Response({
                "status": "error",
                "message": f"Safe usage error: {str(e)}"
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
