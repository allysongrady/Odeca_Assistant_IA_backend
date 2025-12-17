from .serialisers import I_station_shiftSerializers
from rest_flex_fields.views import FlexFieldsModelViewSet
from .models import station_shift
class station_shiftAPIView(FlexFieldsModelViewSet):
    queryset = station_shift.objects.all().order_by('description')
    serializer_class = I_station_shiftSerializers
    filterset_fields = ['code_societe',]