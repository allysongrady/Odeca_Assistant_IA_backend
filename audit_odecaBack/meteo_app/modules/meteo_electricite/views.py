"""
    Author: franssen <franssen@mediabox.bi>
    description: Views pour les infrastructures électriques
    Date: 2026-02-13
"""
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Count, Sum
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoElectricite
from .serializers import (
    MeteoElectriciteSerializer,
    InsertMeteoElectriciteSerializer,
    MeteoElectriciteSummarySerializer
)
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter


class MeteoElectriciteAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoElectricite.objects.all().order_by('id_infrastructure')
    serializer_class_read = MeteoElectriciteSerializer
    serializer_class_write = InsertMeteoElectriciteSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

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
        'code_infrastructure',
        'nom_infrastructure',
        'type_infrastructure',
        'source_energie',
        'etat_infrastructure',
        'operateur',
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
        'latitude',
        'longitude',
    ]

    ordering_fields = [
        'id_infrastructure',
        'nom_infrastructure',
        'type_infrastructure',
        'capacite_mw',
        'date_mise_en_service',
    ]

    ordering = ['id_infrastructure']

    @action(detail=False, methods=['get'])
    def by_type(self, request):
        """Récupérer les infrastructures groupées par type"""
        queryset = self.get_queryset()
        types = queryset.values('type_infrastructure').annotate(
            count=Count('id_infrastructure'),
            total_capacite=Sum('capacite_mw')
        )
        return Response({
            'status': 'success',
            'data': list(types)
        })

    @action(detail=False, methods=['get'])
    def by_source(self, request):
        """Récupérer les infrastructures groupées par source d'énergie"""
        queryset = self.get_queryset()
        sources = queryset.values('source_energie').annotate(
            count=Count('id_infrastructure'),
            total_capacite=Sum('capacite_mw')
        )
        return Response({
            'status': 'success',
            'data': list(sources)
        })

    @action(detail=False, methods=['get'])
    def by_etat(self, request):
        """Récupérer les infrastructures groupées par état"""
        queryset = self.get_queryset()
        etats = queryset.values('etat_infrastructure').annotate(count=Count('id_infrastructure'))
        return Response({
            'status': 'success',
            'data': list(etats)
        })

    @action(detail=False, methods=['get'])
    def summary(self, request):
        """Vue résumée de toutes les infrastructures"""
        queryset = self.get_queryset()
        serializer = MeteoElectriciteSummarySerializer(queryset, many=True)
        return Response({
            'status': 'success',
            'count': len(serializer.data),
            'data': serializer.data
        })
