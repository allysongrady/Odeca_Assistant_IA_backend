# views.py
from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoDiffusionAlert
from .serializers import MeteoDiffusionAlertSerializer, insertMeteoDiffusionAlertSerializers
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter


class MeteoDiffusionAlertAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoDiffusionAlert.objects.all().order_by("-date_created")
    serializer_class_read = MeteoDiffusionAlertSerializer
    serializer_class_write = insertMeteoDiffusionAlertSerializers

    filter_backends = [DjangoFilterBackend, SearchFilter]
    pagination_class = CustomPagination

 