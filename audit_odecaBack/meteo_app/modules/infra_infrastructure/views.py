"""
Author : franssen <franssen@mediabox.bi>
description : Viewsets for meteo infrastructure (infrastructure)
date : 2026-02-16
"""
from rest_flex_fields.views import FlexFieldsModelViewSet
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Count

from cafe_app.utils import CustomPagination, DynamicExpandMixin

from .models import InfraInfrastructure
from .serializers import *


class InfrastructureAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = InfraInfrastructure.objects.all().select_related(
        "infrastructure_type_id",
        "province_id",
        "commune_id",
        "zone_id",
        "colline_id",
    )
    serializer_class_read = InfraInfrastructureSerializer
    serializer_class_write = InsertInfraInfrastructureSerializer

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = [
        'infrastructure_type_id',
        'province_id',
        'commune_id',
        'zone_id',
        'colline_id',
    ]

    permit_list_expands = [
        'infrastructure_type_id',
        'infrastructure_type_id.infra_categorie_id',
        'province_id',
        'commune_id',
        'commune_id.PROVINCE_ID',
        'zone_id',
        'zone_id.COMMUNE_ID',
        'zone_id.COMMUNE_ID.PROVINCE_ID',
        'colline_id',
        'colline_id.ZONE_ID',
        'colline_id.ZONE_ID.COMMUNE_ID',
        'colline_id.ZONE_ID.COMMUNE_ID.PROVINCE_ID',
    ]

    search_fields = [
        'code',
        'nom',
        'infrastructure_type_id__label',
        'province_id__PROVINCE_NAME',
        'province_id__OBJECTIF',
        'province_id__PROVINCE_LONGITUDE',
        'commune_id__COMMUNE_NAME',
        'commune_id__PROVINCE_ID__PROVINCE_NAME',
        'commune_id__PROVINCE_ID__OBJECTIF',
        'commune_id__PROVINCE_ID__PROVINCE_LONGITUDE',
        'zone_id__ZONE_NAME',
        'zone_id__COMMUNE_ID__COMMUNE_NAME',
        'zone_id__COMMUNE_ID__PROVINCE_ID__PROVINCE_NAME',
        'zone_id__COMMUNE_ID__PROVINCE_ID__OBJECTIF',
        'zone_id__COMMUNE_ID__PROVINCE_ID__PROVINCE_LONGITUDE',
        'zone_id__LATITUDE',
        'zone_id__LONGITUDE',
        'colline_id__COLLINE_NAME',
        'colline_id__ZONE_ID__ZONE_NAME',
        'colline_id__ZONE_ID__COMMUNE_ID__COMMUNE_NAME',
        'colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID__PROVINCE_NAME',
        'colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID__OBJECTIF',
        'colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID__PROVINCE_LONGITUDE',
        'colline_id__ZONE_ID__LATITUDE',
        'colline_id__ZONE_ID__LONGITUDE',
        'colline_id__LATITUDE',
        'colline_id__LONGITUDE',
       
    ]

    ordering_fields = [
        "infrastructure_id",
        "nom",
        "criticite",
        "created_at",
        "updated_at",
        "date_mise_en_service",
    ]

    ordering = ["-infrastructure_id"]

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return self.serializer_class_write
        return self.serializer_class_read


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import InfraInfrastructure
from .serializers import InfraInfrastructureDistanceSerializer

class InfrastructureProcheAPIView(APIView):
    
    def get(self, request, *args, **kwargs):
        # 1. Récupération des paramètres envoyés par le front
        lat_user = request.query_params.get('latitude')
        lon_user = request.query_params.get('longitude')
        radius_km = request.query_params.get('radius') # Le rayon max en km

        # Validation rudimentaire des entrées
        if not lat_user or not lon_user or not radius_km:
            return Response(
                {"error": "Veuillez fournir la 'latitude', 'longitude' et le 'radius' en paramètres."},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            lat_user = float(lat_user)
            lon_user = float(lon_user)
            radius_km = float(radius_km)
        except ValueError:
            return Response(
                {"error": "Les paramètres doivent être des nombres valides."},
                status=status.HTTP_400_BAD_REQUEST
            )

        # 2. Formule SQL brute de la distance Haversine (en kilomètres)
        # 6371 est le rayon moyen de la Terre en km.
        # On utilise des placeholders %s pour éviter les injections SQL.
        haversine_query = """
            6371 * acos(
                cos(radians(%s)) * cos(radians(CAST(latitude AS double precision)))
                * cos(radians(CAST(longitude AS double precision)) - radians(%s))
                + sin(radians(%s)) * sin(radians(CAST(latitude AS double precision)))
            )
        """

        # 3. Requête brute filtrée par le rayon et ordonnée par distance croissante
        # Le select dynamique ajoute la colonne "distance_km" au résultat final
        queryset = InfraInfrastructure.objects.raw(
            f"""
            SELECT *, ({haversine_query}) AS distance_km
            FROM "meteo"."infra_infrastructure"
            WHERE latitude IS NOT NULL AND longitude IS NOT NULL
            AND ({haversine_query}) <= %s
            ORDER BY distance_km ASC
            """,
            [lat_user, lon_user, lat_user, lat_user, lon_user, lat_user, radius_km]
        )

        # 4. Sérialisation et réponse
        serializer = InfraInfrastructureDistanceSerializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK) 