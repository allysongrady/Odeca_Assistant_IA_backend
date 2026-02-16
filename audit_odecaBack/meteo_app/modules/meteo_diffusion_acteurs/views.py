# views.py
from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoDiffusionActeurs
from .serializers import MeteoDiffusionActeursSerializer, insertMeteoDiffusionActeursSerializers

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter


class MeteoDiffusionActeursAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoDiffusionActeurs.objects.all().order_by("-date_created")

    serializer_class_read = MeteoDiffusionActeursSerializer
    serializer_class_write = insertMeteoDiffusionActeursSerializers

    filter_backends = [DjangoFilterBackend, SearchFilter]
    pagination_class = CustomPagination
