from .serialisers import J_sites_spidernetSerializer,I_sites_spidernetSerializer
from cafe_app.utils import CustomPagination
from .models import sites_spidernet
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filters import sites_spidernetFilter
from django.db import transaction
from rest_framework.response import Response
from rest_framework import status
from gestionUtilisateur.utils import DynamicExpandMixin
from rest_framework.decorators import action

from starlink_app.modules.starlink_type_kit.models import StarlinkTypeKit
from starlink_app.modules.starlink.starlink_api import getonline_kits
from starlink_app.modules.starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement

class sites_spidernetAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = sites_spidernet.objects.all().order_by('-id')
    serializer_class_read = J_sites_spidernetSerializer
    serializer_class_write = I_sites_spidernetSerializer
    filterset_class = sites_spidernetFilter
    search_fields = [
    'nom_client',
    'telephone_client',
]
    permit_list_expands = [
    
    
        ]
    pagination_class=CustomPagination
    
    @action(detail=False, methods=['get'], url_path='proches')
    def proches(self, request):
        """
        Endpoint : GET /api/sites_spidernet/proches/
        Retourne les acteurs situés dans un rayon donné (en kilomètres).
        """
        # 1. Récupération des paramètres
        lat_user = request.query_params.get('latitude')
        lon_user = request.query_params.get('longitude')
        radius_km = request.query_params.get('radius')
        no_pagination = request.query_params.get('no_pagination', 'false').lower() == 'true'
        expandStarlinkTypeKit = request.query_params.get('expand', None)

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
        # haversine_query = """
        #     6371 * acos(
        #         cos(radians(%s)) * cos(radians(CAST(latitude AS double precision)))
        #         * cos(radians(CAST(longitude AS double precision)) - radians(%s))
        #         + sin(radians(%s)) * sin(radians(CAST(latitude AS double precision)))
        #     )
        # """
        
        haversine_query = """
                6371 * acos(
                    GREATEST(-1, LEAST(1,
                        cos(radians(%s)) * cos(radians(CAST(latitude AS double precision)))
                        * cos(radians(CAST(longitude AS double precision)) - radians(%s))
                        + sin(radians(%s)) * sin(radians(CAST(latitude AS double precision)))
                    ))
                )
            """

        # 3. Exécution de la requête brute filtrée et triée par proximité
        queryset = sites_spidernet.objects.raw(
            f"""
            SELECT *, ({haversine_query}) AS distance_km
            FROM "starlink"."sites_spidernet"
            WHERE latitude IS NOT NULL AND longitude IS NOT NULL
            AND ({haversine_query}) <= %s
            ORDER BY distance_km ASC
            """,
            [lat_user, lon_user, lat_user, lat_user, lon_user, lat_user, radius_km]
        )

            
        # 4. Pagination (Optionnel mais recommandé si tu as beaucoup d'acteurs)
        if no_pagination:
            serializer = J_sites_spidernetSerializer(queryset, many=True)
            
            # --- OPTIMISATION EXPAND UNIQUE REQUÊTE ---
            
            

            # ------------------------------------------

            # Transform the data if needed
            response_data = []
            for item in serializer.data:
                
                response_data.append({
                    "nom_client": item["nom_client"],
                    "telephone_client": item["telephone_client"],
                    "adresse_complete": item["adresse_complete"],
                    "latitude": item["latitude"],
                    "longitude": item["longitude"],
                    "distance_km": item["distance_km"],
                })
            
            return Response(response_data, status=status.HTTP_200_OK)
   
        page = self.paginate_queryset(list(queryset))  # list() ajouté ici pour éviter les crashs de pagination sur RawQuerySet
        if page is not None:
            serializer = J_sites_spidernetSerializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        serializer = J_sites_spidernetSerializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)