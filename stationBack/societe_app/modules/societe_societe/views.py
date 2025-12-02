
from .models import societe_societe
from mixin import DynamicExpandMixin,CustomPagination
from rest_flex_fields.views import FlexFieldsModelViewSet
from django_filters.rest_framework import DjangoFilterBackend as FB
from .serialisers import J_societe_societeSerializers,I_societe_societeSerializers

class societe_societeAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = societe_societe.objects.all().order_by('-id')
    serializer_class_read =J_societe_societeSerializers
    serializer_class_write=I_societe_societeSerializers
    filter_backends = [FB]
    pagination_class=CustomPagination
    filterset_fields = ["pays_id"]
    permit_list_expands = ['pays_id']