from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
import json

from .models import starlink_maintenance_json
from .serialisers import Insertstarlink_maintenance_jsonSerializer


@api_view(['POST'])
@permission_classes([AllowAny])
def starlink_maintenance_json_insert(request):

    objet_envoye_json = json.dumps(request.data)
    data = {
        "json": objet_envoye_json
    }
    serializer = Insertstarlink_maintenance_jsonSerializer(data=data)
    if serializer.is_valid(raise_exception=True):
        serializer.save()

        return Response(
            {"message": "Maintenance JSON enregistré avec succès"},
            status=status.HTTP_200_OK
        )