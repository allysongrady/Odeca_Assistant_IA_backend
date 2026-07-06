

from rest_flex_fields.views import FlexFieldsModelViewSet
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Count

from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import act_actor
from .serializers import *


from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

# Importe ton nouveau sérialiseur de distance
# from .serializers import act_actorDistanceSerializer

class act_actorAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = act_actor.objects.all().order_by("-id")
    serializer_class_read = act_actorSerializer
    serializer_class_write = Insertact_actorSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = ["actor_type_id", "category_id", "province_id", "commune_id", "zone_id", "colline_id", "status"]
    search_fields = ["full_name", "first_name", "last_name", "email", "code"]
    ordering_fields = ["id", "full_name", "created_at"]
    ordering = ["-id"]

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return self.serializer_class_write
        return self.serializer_class_read

    # ── Nouvelle Action Géographique ─────────────────────────────────────
    @action(detail=False, methods=['get'], url_path='proches')
    def proches(self, request):
        """
        Endpoint : GET /api/act_actor/proches/
        Retourne les acteurs situés dans un rayon donné (en kilomètres).
        """
        # 1. Récupération des paramètres
        lat_user = request.query_params.get('latitude')
        lon_user = request.query_params.get('longitude')
        radius_km = request.query_params.get('radius')
        no_pagination = request.query_params.get('no_pagination', 'false').lower() == 'true'

        if not lat_user or not lon_user or not radius_km:
            return Response(
                {"error": "Veuillez fournir 'latitude', 'longitude' et 'radius' en paramètres de requête."},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            lat_user = float(lat_user)
            lon_user = float(lon_user)
            radius_km = float(radius_km)
        except ValueError:
            return Response(
                {"error": "Les paramètres géographiques doivent être des nombres valides."},
                status=status.HTTP_400_BAD_REQUEST
            )

        # 2. Formule de Haversine SQL
        haversine_query = """
            6371 * acos(
                cos(radians(%s)) * cos(radians(CAST(latitude AS double precision)))
                * cos(radians(CAST(longitude AS double precision)) - radians(%s))
                + sin(radians(%s)) * sin(radians(CAST(latitude AS double precision)))
            )
        """

        # 3. Exécution de la requête brute filtrée et triée par proximité
        queryset = act_actor.objects.raw(
            f"""
            SELECT *, ({haversine_query}) AS distance_km
            FROM "meteo"."act_actor"
            WHERE latitude IS NOT NULL AND longitude IS NOT NULL
            AND ({haversine_query}) <= %s
            ORDER BY distance_km ASC
            """,
            [lat_user, lon_user, lat_user, lat_user, lon_user, lat_user, radius_km]
        )

        # 4. Pagination (Optionnel mais recommandé si tu as beaucoup d'acteurs)
        if no_pagination:
            serializer = act_actorDistanceSerializer(queryset, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = act_actorDistanceSerializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        serializer = act_actorDistanceSerializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    

    # @action(detail=False, methods=["get"], url_path="proches")
    # def proches(self, request):
    #     """
    #     GET /api/act_actor/proches/?latitude=-3.37&longitude=29.36&radius=20
    #     """

    #     lat_user = request.query_params.get("latitude")
    #     lon_user = request.query_params.get("longitude")
    #     radius_km = request.query_params.get("radius")
    #     search = request.query_params.get("search", "").strip()

    #     if not lat_user or not lon_user or not radius_km:
    #         return Response(
    #             {
    #                 "error": "Veuillez fournir latitude, longitude et radius."
    #             },
    #             status=status.HTTP_400_BAD_REQUEST,
    #         )

    #     try:
    #         lat_user = float(lat_user)
    #         lon_user = float(lon_user)
    #         radius_km = float(radius_km)
    #     except ValueError:
    #         return Response(
    #             {
    #                 "error": "Latitude, longitude et radius doivent être numériques."
    #             },
    #             status=status.HTTP_400_BAD_REQUEST,
    #         )

    #     haversine_query = """
    #         6371 * acos(
    #             cos(radians(%s))
    #             * cos(radians(CAST(latitude AS double precision)))
    #             * cos(radians(CAST(longitude AS double precision)) - radians(%s))
    #             + sin(radians(%s))
    #             * sin(radians(CAST(latitude AS double precision)))
    #         )
    #     """

    #     sql = f"""
    #         SELECT *,
    #             ({haversine_query}) AS distance_km
    #         FROM meteo.act_actor
    #         WHERE latitude IS NOT NULL
    #         AND longitude IS NOT NULL
    #         AND ({haversine_query}) <= %s
    #     """

    #     params = [
    #         lat_user,
    #         lon_user,
    #         lat_user,
    #         lat_user,
    #         lon_user,
    #         lat_user,
    #         radius_km,
    #     ]

    #     # Recherche
    #     if search:
    #         sql += """
    #         AND (
    #             LOWER(full_name) LIKE LOWER(%s)
    #             OR LOWER(first_name) LIKE LOWER(%s)
    #             OR LOWER(last_name) LIKE LOWER(%s)
    #             OR LOWER(email) LIKE LOWER(%s)
    #             OR LOWER(code) LIKE LOWER(%s)
    #         )
    #         """
    #         keyword = f"%{search}%"
    #         params.extend([keyword] * 5)

    #     # Filtres
    #     filters = {
    #         "actor_type_id": "actor_type_id",
    #         "category_id": "category_id",
    #         "province_id": "province_id",
    #         "commune_id": "commune_id",
    #         "zone_id": "zone_id",
    #         "colline_id": "colline_id",
    #         "status": "status",
    #     }

    #     for param, column in filters.items():
    #         value = request.query_params.get(param)
    #         if value:
    #             sql += f" AND {column} = %s"
    #             params.append(value)

    #     # Tri
    #     ordering = request.query_params.get("ordering", "distance_km")

    #     allowed = [
    #         "distance_km",
    #         "-distance_km",
    #         "full_name",
    #         "-full_name",
    #         "created_at",
    #         "-created_at",
    #         "id",
    #         "-id",
    #     ]

    #     if ordering not in allowed:
    #         ordering = "distance_km"

    #     if ordering.startswith("-"):
    #         sql += f" ORDER BY {ordering[1:]} DESC"
    #     else:
    #         sql += f" ORDER BY {ordering} ASC"

    #     queryset = list(act_actor.objects.raw(sql, params))

    #     page = self.paginate_queryset(queryset)

    #     if page is not None:
    #         serializer = act_actorDistanceSerializer(page, many=True)
    #         return self.get_paginated_response(serializer.data)

    #     serializer = act_actorDistanceSerializer(queryset, many=True)
    #     return Response(serializer.data)
    
    
    
    queryset = act_actor.objects.all().order_by("-id")
    serializer_class_read = act_actorSerializer
    serializer_class_write = Insertact_actorSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    # 1. Mise à jour des filtres disponibles (selon les nouveaux attributs)
    filterset_fields = [
        "actor_type_id",     # Remplace type_acteur_id
        "category_id",       # Nouveau champ disponible
        "province_id",
        "commune_id",
        "zone_id",
        "colline_id",
        "status",            # Remplace is_active ('ACTIVE', etc.)
    ]

    # 2. Mise à jour des champs de recherche textuelle
    search_fields = ["full_name", "first_name", "last_name", "email", "code"]

    # 3. Mise à jour des critères de tri autorisés
    ordering_fields = ["id", "full_name", "created_at", "updated_at"]
    ordering = ["-id"]       # Tri par défaut du plus récent au plus ancien

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return self.serializer_class_write
        return self.serializer_class_read