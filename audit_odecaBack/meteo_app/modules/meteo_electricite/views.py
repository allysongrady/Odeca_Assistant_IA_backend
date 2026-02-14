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
        'id_infrastructure',
        'code_infrastructure',
        'type_infrastructure',
        'source_energie',
        'etat_infrastructure',
        'status',
        'province_id',
        'commune_id',
    ]

    permit_list_expands = []

    search_fields = [
        'nom_infrastructure',
        'code_infrastructure',
        'operateur',
        'observations',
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
