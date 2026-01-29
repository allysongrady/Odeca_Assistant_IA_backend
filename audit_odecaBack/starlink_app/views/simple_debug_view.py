from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
import sys
import django


class SimpleDebugView(APIView):
    """
    Simple debug view for troubleshooting
    """
    
    def get(self, request):
        """
        Get debug information
        """
        debug_info = {
            "python_version": sys.version,
            "django_version": django.get_version(),
            "request_method": request.method,
            "request_path": request.path,
            "user_authenticated": request.user.is_authenticated if hasattr(request, 'user') else False
        }
        
        return Response(debug_info, status=status.HTTP_200_OK)
