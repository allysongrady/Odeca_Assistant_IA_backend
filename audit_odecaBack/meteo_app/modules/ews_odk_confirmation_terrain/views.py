from rest_framework.decorators import api_view, permission_classes
from rest_framework import permissions, status
from rest_framework.response import Response
from .serializers import OdkConfirmationJsonSerializer
import json

@api_view(["POST"])
@permission_classes([permissions.AllowAny])
def kobo_confirmation_terrain(request):
    json_str = json.dumps(request.data, ensure_ascii=False)

    serializer = OdkConfirmationJsonSerializer(data={
        "json": json_str,
        "traiter": 0
    })
    serializer.is_valid(raise_exception=True)
    obj = serializer.save()

    return Response(
        {"message": "ODK données enregistrées", "id_json": obj.id_json},
        status=status.HTTP_201_CREATED
    )
