"""
    Author: franssen <franssen@mediabox.bi>
    description: Views pour les ponts
    Date: 2026-02-13
"""
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Count
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoPonts
from .serializers import (
    MeteoPontsSerializer,
    InsertMeteoPontsSerializer,
    MeteoPontsSummarySerializer
)
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter


class MeteoPontsAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoPonts.objects.all().order_by('id_pont')
    serializer_class_read = MeteoPontsSerializer
    serializer_class_write = InsertMeteoPontsSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = [
        'id_pont',
        'code_pont',
        'type_pont',
        'riviere',
        'etat_pont',
        'status',
        'province_id',
        'commune_id',
    ]

    permit_list_expands = []

    search_fields = [
        'nom_pont',
        'code_pont',
        'riviere',
        'observations',
    ]

    ordering_fields = [
        'id_pont',
        'nom_pont',
        'type_pont',
        'longueur_m',
        'etat_pont',
        'date_construction',
    ]

    ordering = ['id_pont']

    @action(detail=False, methods=['get'])
    def by_type(self, request):
        """Récupérer les ponts groupés par type"""
        queryset = self.get_queryset()
        types = queryset.values('type_pont').annotate(count=Count('id_pont'))
        return Response({
            'status': 'success',
            'data': list(types)
        })

    @action(detail=False, methods=['get'])
    def by_etat(self, request):
        """Récupérer les ponts groupées par état"""
        queryset = self.get_queryset()
        etats = queryset.values('etat_pont').annotate(count=Count('id_pont'))
        return Response({
            'status': 'success',
            'data': list(etats)
        })

    @action(detail=False, methods=['get'])
    def summary(self, request):
        """Vue résumée de tous les ponts"""
        queryset = self.get_queryset()
        serializer = MeteoPontsSummarySerializer(queryset, many=True)
        return Response({
            'status': 'success',
            'count': len(serializer.data),
            'data': serializer.data
        })
