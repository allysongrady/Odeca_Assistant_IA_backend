from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoWeatherStationMeteo
from .serializers import InsertMeteoWeatherStationSerializer, MeteoWeatherStationMeteoSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter
from rest_framework.decorators import action
from rest_framework.response import Response

class MeteoWeatherStationMeteoAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = MeteoWeatherStationMeteo.objects.all().order_by('id')
    serializer_class_read=MeteoWeatherStationMeteoSerializer
    serializer_class_write = InsertMeteoWeatherStationSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    pagination_class=CustomPagination

    filterset_fields = [
      'province_id',
      'commune_id',
      'commune_id__PROVINCE_ID',
      'zone_id',
      'zone_id__COMMUNE_ID',
      'zone_id__COMMUNE_ID__PROVINCE_ID',
      'colline_id',
      'colline_id__ZONE_ID',
      'colline_id__ZONE_ID__COMMUNE_ID',
      'colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID',
      'indicator_type_source_id',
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
    ]

    search_fields = [
        'station_id',
        'description',
        'nom',
        'persone_nom',
        'personne_prenom',
        'personne_email',
        'personne_tel',
        'timezone',
        'altitude',
        'temperature',
        'humidite',
        'precipitation_24h',
        'vitesse_vent',
        'direction_vent',
        'pression',
        'statut',
        'derniere_mesure',
    ]

    @action(detail=False, methods=['get'], url_path='by-province')
    def by_province(self, request, province_id=None):
        """Get weather stations by province or all provinces grouped"""
        if province_id:
            # Return stations for specific province
            queryset = self.get_queryset().filter(province_id=province_id)
            page = self.paginate_queryset(queryset)
            if page is not None:
                serializer = self.get_serializer(page, many=True)
                return self.get_paginated_response(serializer.data)
            serializer = self.get_serializer(queryset, many=True)
            return Response(serializer.data)
        else:
            # Return all provinces with their stations
            from localisation_app.modules.provinces.models import syst_provinces
            from django.db.models import Prefetch
            
            provinces = syst_provinces.objects.all()
            result = []
            
            for province in provinces:
                stations = self.get_queryset().filter(province_id=province.PROVINCE_ID)
                serializer = self.get_serializer(stations, many=True)
                
                result.append({
                    'province_id': province.PROVINCE_ID,
                    'province_name': province.PROVINCE_NAME,
                    'province_objectif': province.OBJECTIF,
                    'stations_count': len(stations),
                    'stations': serializer.data
                })
            
            return Response({
                'status': 'success',
                'count': len(result),
                'data': result
            })