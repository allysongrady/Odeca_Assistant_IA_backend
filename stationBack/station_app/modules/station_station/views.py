from .serialisers import I_station_stationSerializers
from rest_flex_fields.views import FlexFieldsModelViewSet
from .models import station_station
class station_stationAPIView(FlexFieldsModelViewSet):
    queryset = station_station.objects.all().order_by('-id')
    serializer_class = I_station_stationSerializers