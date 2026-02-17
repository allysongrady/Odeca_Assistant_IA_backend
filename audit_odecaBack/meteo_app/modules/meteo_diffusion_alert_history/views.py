from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status

from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin

from .models import MeteoDiffusionAlertHistory
from .serializers import (
    MeteoDiffusionAlertHistorySerializer,
    InsertMeteoDiffusionAlertHistorySerializer
)

class MeteoDiffusionAlertHistoryAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoDiffusionAlertHistory.objects.all().order_by("-date_insertion")

    serializer_class_read = MeteoDiffusionAlertHistorySerializer
    serializer_class_write = InsertMeteoDiffusionAlertHistorySerializer

    filter_backends = [DjangoFilterBackend, SearchFilter]
    pagination_class = CustomPagination

    filterset_fields = ["diffusion_alert_id", "statut", "user_id"]
    search_fields = []  # statut est un int -> pas de search text utile
