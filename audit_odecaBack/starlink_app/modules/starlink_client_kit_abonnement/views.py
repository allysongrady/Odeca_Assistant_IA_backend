from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import StarlinkClientKitAbonnement
from .serialisers import StarlinkClientKitAbonnementSerializer, InsertStarlinkClientKitAbonnementSerializer
from .filters import StarlinkClientKitAbonnementFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

class StarlinkClientKitAbonnementAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkClientKitAbonnement.objects.all().order_by('id')
    serializer_class_read = StarlinkClientKitAbonnementSerializer
    serializer_class_write = InsertStarlinkClientKitAbonnementSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_class = StarlinkClientKitAbonnementFilter
    pagination_class = CustomPagination
    search_fields = ['code_client', 'service_line', 'site']
    permit_list_expands = [
        'type_kit',
        'type_abonnement',
    ]