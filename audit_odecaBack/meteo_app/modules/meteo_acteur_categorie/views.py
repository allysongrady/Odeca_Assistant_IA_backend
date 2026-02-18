
from rest_flex_fields.views import FlexFieldsModelViewSet
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoActeurCategorie
from .serializers import (InsertMeteoActeurCategorieSerializer, MeteoActeurCategorieSerializer)


class MeteoActeurCategorieAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoActeurCategorie.objects.all()
    serializer_class_read = MeteoActeurCategorieSerializer
    serializer_class_write = InsertMeteoActeurCategorieSerializer

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = ["id","code", "created_at"]
    search_fields = ["label", "code"]
    ordering_fields = ["id", "created_at"]
    ordering = ["id"]

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return self.serializer_class_write
        return self.serializer_class_read

