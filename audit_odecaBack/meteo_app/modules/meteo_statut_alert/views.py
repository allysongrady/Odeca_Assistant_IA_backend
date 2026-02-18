"""
    Author : Kiro AI
    description : Viewset pour les statuts d'alertes
    date : 2026-02-18
"""

from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoStatutAlert
from .serializers import MeteoStatutAlertSerializer, InsertMeteoStatutAlertSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter


class MeteoStatutAlertAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoStatutAlert.objects.all().order_by('id')
    serializer_class_read = MeteoStatutAlertSerializer
    serializer_class_write = InsertMeteoStatutAlertSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = [
        'description',
    ]

    search_fields = [
        'description',
    ]

    ordering_fields = [
        'description',
        'id',
    ]

    ordering = ['id']

    def get_serializer_class(self):
        """Sélectionner le serializer approprié selon l'action"""
        if self.action in ['create', 'update', 'partial_update']:
            return self.serializer_class_write
        return self.serializer_class_read

    def paginate_queryset(self, queryset):
        no_pagination = self.request.query_params.get('no_pagination', 'false').lower() == 'true'
        if no_pagination:
            return None
        return super().paginate_queryset(queryset)
