from .serialisers import I_station_shiftSerializers
from rest_flex_fields.views import FlexFieldsModelViewSet
from .models import station_shift

from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import SearchFilter as SF
class station_shiftAPIView(FlexFieldsModelViewSet):
    queryset = station_shift.objects.all().order_by('description')
    serializer_class = I_station_shiftSerializers
    filter_backends = [FB]
    filterset_fields = [
        'code_societe',]