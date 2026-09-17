# views.py
from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import InsattationKitStarlinkJson
from .serializers import InsattationKitStarlinkJsonSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter


from rest_framework.decorators import api_view ,permission_classes
from rest_framework import permissions
import json
from rest_framework.response import Response
from rest_framework import status



from datetime import datetime
from django.db import transaction
from rest_framework.permissions import AllowAny


class InsattationKitStarlinkJsonAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = InsattationKitStarlinkJson.objects.all().order_by('-date_insertion')
    serializer_class = InsattationKitStarlinkJsonSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    pagination_class=CustomPagination 
    search_fields = [
        'data_json'
    ]
    filterset_fields = [
        'id_json',
        'traite',
        'date_insertion',
    ]

@api_view(['POST'])
# @permission_classes([permissions.AllowAny])
def installation_kit_starlink_json_insert(request):
    objet_envoye_json = json.dumps(request.data)  # Convertir l'objet JSON en une chaîne JSON valide

    # Assigner un nom à l'objet envoyé sous la clé "JSON" 
    data = {"data_json": objet_envoye_json}
    starlink_survey_json = InsattationKitStarlinkJsonSerializer(data=data)
    if starlink_survey_json.is_valid(raise_exception=True):
        starlink_survey_json.save() 
       
        return Response({"message": "Données enregistrées avec succès"}, status=status.HTTP_200_OK)
    