from .serialisers import J_starlink_installationSerializer,I_starlink_installationSerializer
from cafe_app.utils import CustomPagination
from .models import starlink_installation
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filters import starlink_installationFilter
from django.db import transaction
from rest_framework.response import Response
from rest_framework import status
from gestionUtilisateur.utils import DynamicExpandMixin
from rest_framework.decorators import action

from starlink_app.modules.starlink_type_kit.models import StarlinkTypeKit
from starlink_app.modules.starlink.starlink_api import *
from starlink_app.modules.starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement
from django.core.cache import cache
from django.db.models import Q

class starlink_installationAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = starlink_installation.objects.all().order_by('-date_insertion')
    serializer_class_read = J_starlink_installationSerializer
    serializer_class_write = I_starlink_installationSerializer
    filterset_class = starlink_installationFilter
    search_fields = [
    'nom_client',
    'code_client',
    'personne_contact',
    'telephone',
    'adresse_email',
    'site',
    'adresse_site',
    'latitude',
    'longitude',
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
    'type_kit_id__nom',
    'type_kit_id__image',
    'type_abonnement_id__description',
    'numero_kit',
    'probleme',
    'solution',
    'element_restant',
    'nom_representant',
    'fonction_representant',
    'signature_representant',
    'path_photo',
    'path_signature',
    'path_kit_installe',
    'facture_kit',
    'reference_demande',
    'device',
    'autre_secteur_activite',
    'id_secteur_activite__secteur_activite'
]
    permit_list_expands = [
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
    'type_kit_id',
    'type_abonnement_id',
    'id_secteur_activite',
    
        ]
    pagination_class=CustomPagination
    
    # @action(detail=False, methods=['get'], url_path='proches')
    # def proches(self, request):
    #     """
    #     Endpoint : GET /api/starlink_installation/proches/
    #     Retourne les acteurs situés dans un rayon donné (en kilomètres).
    #     """
    #     # 1. Récupération des paramètres
    #     lat_user = request.query_params.get('latitude')
    #     lon_user = request.query_params.get('longitude')
    #     radius_km = request.query_params.get('radius')
    #     no_pagination = request.query_params.get('no_pagination', 'false').lower() == 'true'
    #     expandStarlinkTypeKit = request.query_params.get('expand', None)

    #     if not lat_user or not lon_user or not radius_km:
    #         return Response(
    #             {"error": "Veuillez fournir 'latitude', 'longitude' et 'radius' en paramètres de requête."},
    #             status=status.HTTP_400_BAD_REQUEST
    #         )

    #     try:
    #         lat_user = float(lat_user)
    #         lon_user = float(lon_user)
    #         radius_km = float(radius_km)
    #     except ValueError:
    #         return Response(
    #             {"error": "Les paramètres géographiques doivent être des nombres valides."},
    #             status=status.HTTP_400_BAD_REQUEST
    #         )

    #     # 2. Formule de Haversine SQL
    #     # haversine_query = """
    #     #     6371 * acos(
    #     #         cos(radians(%s)) * cos(radians(CAST(latitude AS double precision)))
    #     #         * cos(radians(CAST(longitude AS double precision)) - radians(%s))
    #     #         + sin(radians(%s)) * sin(radians(CAST(latitude AS double precision)))
    #     #     )
    #     # """
    #     haversine_query = """
    #             6371 * acos(
    #                 GREATEST(-1, LEAST(1,
    #                     cos(radians(%s)) * cos(radians(CAST(latitude AS double precision)))
    #                     * cos(radians(CAST(longitude AS double precision)) - radians(%s))
    #                     + sin(radians(%s)) * sin(radians(CAST(latitude AS double precision)))
    #                 ))
    #             )
    #         """

    #     # 3. Exécution de la requête brute filtrée et triée par proximité
    #     queryset = starlink_installation.objects.raw(
    #         f"""
    #         SELECT *, ({haversine_query}) AS distance_km
    #         FROM "starlink"."starlink_installation"
    #         WHERE latitude IS NOT NULL AND longitude IS NOT NULL
    #         AND ({haversine_query}) <= %s
    #         ORDER BY distance_km ASC
    #         """,
    #         [lat_user, lon_user, lat_user, lat_user, lon_user, lat_user, radius_km]
    #     )

            
    #     # 4. Pagination (Optionnel mais recommandé si tu as beaucoup d'acteurs)
    #     if no_pagination:
    #         serializer = J_starlink_installationSerializer(queryset, many=True)
            
    #         # --- OPTIMISATION EXPAND UNIQUE REQUÊTE ---
            
            

    #         # ------------------------------------------

    #         # Transform the data if needed
    #         response_data = []
    #         for item in serializer.data:
                
    #             numero_kit = item["numero_kit"]

    #             kitDevice_id = StarlinkClientKitAbonnement.objects.filter(kit_number=numero_kit).first()

    #             kit_mapping = {}
    #             if expandStarlinkTypeKit == 'type_kit_id':
    #                 kit_ids =StarlinkTypeKit.objects.filter(id=item.get("type_kit_id")).first()
    #                 if kit_ids:
    #                     kit_mapping = {
    #                         "id": kit_ids.id,
    #                         "nom": kit_ids.nom,
    #                         # "image": kit_ids.image,
    #                         "htva": kit_ids.htva,
    #                         "tva": kit_ids.tva,
    #                         "ttc": kit_ids.ttc,
    #                         "prix": kit_ids.prix,
    #                     }
    #             response_data.append({
    #                 "starlink_installation_id": item["starlink_installation_id"],
    #                 "nom_client": item["nom_client"],
    #                 "code_client": item["code_client"],
    #                 "personne_contact": item["personne_contact"],
    #                 "telephone": item["telephone"],
    #                 "adresse_email": item["adresse_email"],
    #                 "site": item["site"],
    #                 "adresse_site": item["adresse_site"],
    #                 "latitude": item["latitude"],
    #                 "longitude": item["longitude"],
    #                 # Remplacement sécurisé et sans crash N+1
    #                 "type_kit_id": kit_mapping if expandStarlinkTypeKit == 'type_kit_id' else item["type_kit_id"],
    #                 "numero_kit": item["numero_kit"],
    #                 "distance_km": item["distance_km"],
    #                 "status_device": getonline_kits(kitDevice_id.device_id) if kitDevice_id else None,
    #             })
            
    #         return Response(response_data, status=status.HTTP_200_OK)
   
    #     page = self.paginate_queryset(list(queryset))  # list() ajouté ici pour éviter les crashs de pagination sur RawQuerySet
    #     if page is not None:
    #         serializer = J_starlink_installationSerializer(page, many=True)
    #         return self.get_paginated_response(serializer.data)

    #     serializer = J_starlink_installationSerializer(queryset, many=True)
    #     return Response(serializer.data, status=status.HTTP_200_OK)
    
    

    @action(detail=False, methods=['get'], url_path='proches')
    def proches(self, request):
        """
        Endpoint : GET /api/starlink_installation/proches/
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
        queryset = starlink_installation.objects.raw(
            f"""
            SELECT *, ({haversine_query}) AS distance_km
            FROM "starlink"."starlink_installation"
            WHERE latitude IS NOT NULL AND longitude IS NOT NULL
            AND ({haversine_query}) <= %s
            ORDER BY distance_km ASC
            """,
            [lat_user, lon_user, lat_user, lat_user, lon_user, lat_user, radius_km]
        )

        # 4. Pagination
        if no_pagination:
            serializer = J_starlink_installationSerializer(queryset, many=True)
            
            # --- OPTIMISATION: Récupérer toutes les données en une seule fois ---
            response_data = self.build_response_data(
                serializer.data, 
                expandStarlinkTypeKit
            )
            
            return Response(response_data, status=status.HTTP_200_OK)
        
        page = self.paginate_queryset(list(queryset))
        if page is not None:
            serializer = J_starlink_installationSerializer(page, many=True)
            response_data = self.build_response_data(
                serializer.data, 
                expandStarlinkTypeKit
            )
            return self.get_paginated_response(response_data)

        serializer = J_starlink_installationSerializer(queryset, many=True)
        response_data = self.build_response_data(
            serializer.data, 
            expandStarlinkTypeKit
        )
        return Response(response_data, status=status.HTTP_200_OK)

    def build_response_data(self, data, expandStarlinkTypeKit=None):
        """
        Construit les données de réponse avec optimisation des requêtes
        """
        if not data:
            return []
        
        # 1. Récupérer TOUS les numéros de kit en une seule fois
        kit_numbers = [item.get("numero_kit") for item in data if item.get("numero_kit")]
        
        # 2. Précharger tous les abonnements en UNE SEULE requête
        abonnements_map = {}
        if kit_numbers:
            abonnements = StarlinkClientKitAbonnement.objects.filter(
                kit_number__in=kit_numbers
            ).select_related('device_id')
            abonnements_map = {a.kit_number: a for a in abonnements}
        
        # 3. Récupérer les statuts des kits en UNE SEULE fois (avec cache)
        kit_status_map = self.get_kit_status_map()
        
        # 4. Précharger les types de kits si nécessaire
        kit_types_map = {}
        if expandStarlinkTypeKit == 'type_kit_id':
            type_kit_ids = [item.get("type_kit_id") for item in data if item.get("type_kit_id")]
            if type_kit_ids:
                kit_types = StarlinkTypeKit.objects.filter(id__in=type_kit_ids)
                kit_types_map = {kt.id: kt for kt in kit_types}
        
        # 5. Construire la réponse
        response_data = []
        for item in data:
            numero_kit = item.get("numero_kit")
            
            # Récupérer l'abonnement préchargé
            kit_abonnement = abonnements_map.get(numero_kit)
            
            # Déterminer le statut
            status_device = None
            device_id = None
            
            if kit_abonnement:
                device_id = kit_abonnement.device_id
                if device_id:
                    status_device = kit_status_map.get(device_id, False)
            
            # Gérer le type de kit
            kit_mapping = None
            if expandStarlinkTypeKit == 'type_kit_id':
                type_kit_id = item.get("type_kit_id")
                kit_type = kit_types_map.get(type_kit_id)
                if kit_type:
                    kit_mapping = {
                        "id": kit_type.id,
                        "nom": kit_type.nom,
                        "htva": kit_type.htva,
                        "tva": kit_type.tva,
                        "ttc": kit_type.ttc,
                        "prix": kit_type.prix,
                    }
            
            response_item = {
                "starlink_installation_id": item.get("starlink_installation_id"),
                "nom_client": item.get("nom_client"),
                "code_client": item.get("code_client"),
                "personne_contact": item.get("personne_contact"),
                "telephone": item.get("telephone"),
                "adresse_email": item.get("adresse_email"),
                "site": item.get("site"),
                "adresse_site": item.get("adresse_site"),
                "latitude": item.get("latitude"),
                "longitude": item.get("longitude"),
                "numero_kit": numero_kit,
                "distance_km": item.get("distance_km"),
                "status_device": status_device,
                "device_id": device_id,  # Ajout pour debug
            }
            
            # Ajouter le type de kit (expandé ou non)
            if expandStarlinkTypeKit == 'type_kit_id':
                response_item["type_kit"] = kit_mapping if kit_mapping else item.get("type_kit_id")
            else:
                response_item["type_kit_id"] = item.get("type_kit_id")
            
            response_data.append(response_item)
        
        return response_data

    def get_kit_status_map(self):
        """
        Récupère les statuts des kits avec cache pour éviter les appels répétés à l'API
        """
        cache_key = 'starlink_kit_status_map'
        kit_status_map = cache.get(cache_key)
        
        if kit_status_map is None:
            try:
                api = StableStarlinkAPI()
                telemetry_data = api.fetch()
                
                if telemetry_data:
                    kits_data = api.get_kits()
                    kit_status_map = {
                        kit['device_id']: kit['status']['online'] 
                        for kit in kits_data
                    }
                else:
                    kit_status_map = {}
                
                # Cache pendant 5 minutes
                cache.set(cache_key, kit_status_map, 300)
                
            except Exception as e:
                logger.error(f"Erreur lors de la récupération des statuts: {e}")
                kit_status_map = {}
        
        return kit_status_map
    