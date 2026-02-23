from rest_framework.decorators import api_view, permission_classes
from rest_framework import permissions, status
from rest_framework.response import Response
from .serializers import MeteoJsonObservationSerializer
import json

@api_view(["POST"])
@permission_classes([permissions.AllowAny])
def kobo_observation_ingest(request):
    json_str = json.dumps(request.data, ensure_ascii=False)

    serializer = MeteoJsonObservationSerializer(data={
        "json": json_str,
        "json_meteo": None,
        "source": "odk",
        "traiter": 0
    })
    serializer.is_valid(raise_exception=True)
    obj = serializer.save()

    return Response(
        {"message": "ODK données enregistrées", "id_json": obj.id_json},
        status=status.HTTP_201_CREATED
    )

@api_view(["POST"])
@permission_classes([permissions.AllowAny])
def kobo_observation_meteo(request):
    json_str = json.dumps(request.data, ensure_ascii=False)

    serializer = MeteoJsonObservationSerializer(data={
        "json": None,
        "json_meteo": json_str,
        "source": "meteo_station",
        "traiter": 0
    })
    serializer.is_valid(raise_exception=True)
    obj = serializer.save()

    return Response(
        {"message": "Données météo enregistrées", "id_json": obj.id_json},
        status=status.HTTP_201_CREATED
    )

