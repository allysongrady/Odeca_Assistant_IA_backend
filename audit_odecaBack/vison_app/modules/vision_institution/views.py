from .models import vision_institution
from .serialisers import vision_institutionSerializers
from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend

from rest_framework.decorators import api_view
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

class vision_institutionAPIView(viewsets.ModelViewSet):
    queryset = vision_institution.objects.all().order_by('DESCRIPTION')
    serializer_class=vision_institutionSerializers



# @api_view(['GET'])
# def get_vision_2040_2026(request):

  