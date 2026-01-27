from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import StarlinkTypeKit
from .serialisers import StarlinkTypeKitSerializer, InsertStarlinkTypeKitSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

class StarlinkTypeKitAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkTypeKit.objects.all().order_by('id')
    serializer_class_read = StarlinkTypeKitSerializer
    serializer_class_write = InsertStarlinkTypeKitSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    pagination_class = CustomPagination
    search_fields = ['nom', 'description']
    filterset_fields = ['nom', 'prix']