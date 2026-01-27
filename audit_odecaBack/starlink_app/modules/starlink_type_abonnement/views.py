from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import StarlinkTypeAbonnement
from .serialisers import StarlinkTypeAbonnementSerializer, InsertStarlinkTypeAbonnementSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

class StarlinkTypeAbonnementAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkTypeAbonnement.objects.all().order_by('id')
    serializer_class_read = StarlinkTypeAbonnementSerializer
    serializer_class_write = InsertStarlinkTypeAbonnementSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    pagination_class = CustomPagination
    search_fields = ['description']
    filterset_fields = ['prix_htva', 'prix_ttc', 'prix_bif']