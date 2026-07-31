from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import starlink_contact_sens
from .serialisers import J_StarlinkContactSensSerializer, I_StarlinkContactSensSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

class StarlinkContactSensAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_contact_sens.objects.all().order_by('id')
    serializer_class_read = J_StarlinkContactSensSerializer
    serializer_class_write = I_StarlinkContactSensSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    pagination_class = CustomPagination
    search_fields = ['description']
    filterset_fields = ['description']