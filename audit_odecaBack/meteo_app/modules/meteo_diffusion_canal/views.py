# views.py
from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoDiffusionCanal
from .serializers import MeteoDiffusionCanalSerializer, InsertMeteoDiffusionCanalSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter


class MeteoDiffusionCanalAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoDiffusionCanal.objects.all().order_by("canal_id")
    serializer_class_read = MeteoDiffusionCanalSerializer
    serializer_class_write = InsertMeteoDiffusionCanalSerializer

    filter_backends = [DjangoFilterBackend, SearchFilter]
    pagination_class = CustomPagination

    search_fields = [
        "canal_nom"
    ]

    filterset_fields = [
        "canal_id",
        "canal_nom",
    ]
