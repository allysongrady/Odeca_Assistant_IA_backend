"""
    Author: franssen <franssen@mediabox.bi>
    description: Views pour les universités
    Date: 2026-02-13
"""
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Count, Sum
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoUniversite
from .serializers import (
    MeteoUniversiteSerializer,
    InsertMeteoUniversiteSerializer,
    MeteoUniversiteSummarySerializer
)
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter


class MeteoUniversiteAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoUniversite.objects.all().order_by('id_universite')
    serializer_class_read = MeteoUniversiteSerializer
    serializer_class_write = InsertMeteoUniversiteSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = [
        'id_universite',
        'code_universite',
        'type_etablissement',
        'secteur',
        'status',
        'province_id',
        'commune_id',
    ]

    permit_list_expands = []

    search_fields = [
        'nom_universite',
        'sigle',
        'adresse',
        'observations',
    ]

    ordering_fields = [
        'id_universite',
        'nom_universite',
        'type_etablissement',
        'nombre_etudiants',
        'date_creation',
    ]

    ordering = ['id_universite']

    @action(detail=False, methods=['get'])
    def by_type(self, request):
        """Récupérer les universités groupées par type"""
        queryset = self.get_queryset()
        types = queryset.values('type_etablissement').annotate(
            count=Count('id_universite'),
            total_etudiants=Sum('nombre_etudiants')
        )
        return Response({
            'status': 'success',
            'data': list(types)
        })

    @action(detail=False, methods=['get'])
    def by_secteur(self, request):
        """Récupérer les universités groupées par secteur"""
        queryset = self.get_queryset()
        secteurs = queryset.values('secteur').annotate(count=Count('id_universite'))
        return Response({
            'status': 'success',
            'data': list(secteurs)
        })

    @action(detail=False, methods=['get'])
    def summary(self, request):
        """Vue résumée de toutes les universités"""
        queryset = self.get_queryset()
        serializer = MeteoUniversiteSummarySerializer(queryset, many=True)
        return Response({
            'status': 'success',
            'count': len(serializer.data),
            'data': serializer.data
        })
