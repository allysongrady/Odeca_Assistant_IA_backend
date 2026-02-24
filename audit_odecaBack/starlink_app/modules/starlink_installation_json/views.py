from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination

from rest_framework.decorators import api_view ,permission_classes
from rest_framework import permissions
import json
from rest_framework.response import Response
from rest_framework import status
from .serialisers import *
from .models import starlink_installation_json

from datetime import datetime
from django.db import transaction
from rest_framework.permissions import AllowAny



class starlink_installation_jsonAPIView(FlexFieldsModelViewSet):
    queryset = starlink_installation_json.objects.all().order_by('date_insertion')
    serializer_class = Insertstarlink_installation_jsonSerializer
    paggination_class = CustomPagination
    


@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def starlink_installation_json_insert(request):
    objet_envoye_json = json.dumps(request.data)  # Convertir l'objet JSON en une chaîne JSON valide

    # Assigner un nom à l'objet envoyé sous la clé "JSON" 
    data = {"data_json": objet_envoye_json}
    starlink_installation_json = Insertstarlink_installation_jsonSerializer(data=data)
    if starlink_installation_json.is_valid(raise_exception=True):
        starlink_installation_json.save()
       
        return Response({"message": "Données enregistrées avec succès"}, status=status.HTTP_200_OK)
    
