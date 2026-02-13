"""
    Author: franssen <franssen@mediabox.bi>
    description: Views pour les districts météo
    Date: 2026-02-13
"""

from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Count, Q
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoDistrict
from .serializers import (
    MeteoDistrictSerializer,
    InsertMeteoDistrictSerializer,
    MeteoDistrictSummarySerializer,
    MeteoDistrictContactSerializer
)
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter


class MeteoDistrictAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoDistrict.objects.all().order_by('district_id')
    serializer_class_read = MeteoDistrictSerializer
    serializer_class_write = InsertMeteoDistrictSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = [
        'district_id',
        'province_id',
        'is_beneficiaire',
        'is_covid',
    ]

    permit_list_expands = []

    search_fields = [
        'nom_district',
        'adresse',
        'nom_responsable',
        'email',
    ]

    ordering_fields = [
        'district_id',
        'nom_district',
        'nom_responsable',
        'province_id',
    ]

    ordering = ['district_id']

    @action(detail=False, methods=['get'])
    def by_province(self, request):
        """Récupérer les districts groupés par province"""
        queryset = self.get_queryset()
        provinces = queryset.values('province_id').annotate(count=Count('district_id'))
        return Response({
            'status': 'success',
            'data': list(provinces)
        })

    @action(detail=False, methods=['get'])
    def beneficiaires(self, request):
        """Récupérer uniquement les districts bénéficiaires"""
        queryset = self.get_queryset().filter(is_beneficiaire=1)
        serializer = MeteoDistrictSummarySerializer(queryset, many=True)
        return Response({
            'status': 'success',
            'count': len(serializer.data),
            'data': serializer.data
        })

    @action(detail=False, methods=['get'])
    def covid(self, request):
        """Récupérer uniquement les districts COVID"""
        queryset = self.get_queryset().filter(is_covid=1)
        serializer = MeteoDistrictSummarySerializer(queryset, many=True)
        return Response({
            'status': 'success',
            'count': len(serializer.data),
            'data': serializer.data
        })

    @action(detail=False, methods=['get'])
    def search_by_name(self, request):
        """Rechercher par nom de district (insensible à la casse)"""
        query = request.query_params.get('q', '')
        if not query:
            return Response(
                {'status': 'error', 'message': 'Paramètre q requis'},
                status=status.HTTP_400_BAD_REQUEST
            )
        queryset = self.get_queryset().filter(nom_district__icontains=query)
        serializer = MeteoDistrictSummarySerializer(queryset, many=True)
        return Response({
            'status': 'success',
            'count': len(serializer.data),
            'data': serializer.data
        })

    @action(detail=False, methods=['get'])
    def contacts(self, request):
        """Vue des informations de contact de tous les districts"""
        queryset = self.get_queryset()
        serializer = MeteoDistrictContactSerializer(queryset, many=True)
        return Response({
            'status': 'success',
            'count': len(serializer.data),
            'data': serializer.data
        })

    @action(detail=True, methods=['get'])
    def contact(self, request, pk=None):
        """Informations de contact d'un district spécifique"""
        district = self.get_object()
        serializer = MeteoDistrictContactSerializer(district)
        return Response({
            'status': 'success',
            'data': serializer.data
        })

    @action(detail=False, methods=['get'])
    def summary(self, request):
        """Vue résumée de tous les districts"""
        queryset = self.get_queryset()
        serializer = MeteoDistrictSummarySerializer(queryset, many=True)
        return Response({
            'status': 'success',
            'count': len(serializer.data),
            'data': serializer.data
        })
