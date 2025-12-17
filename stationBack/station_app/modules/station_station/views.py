from datetime import date
from django.db.models import Max
from .models import station_station
from .serialisers import I_station_stationSerializers,Station_societeSerializer
from rest_flex_fields.views import FlexFieldsModelViewSet
from mixin import DynamicExpandMixin
from .models import station_station

class station_stationAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = station_station.objects.all().order_by('-id')
    serializer_class = I_station_stationSerializers
    filterset_fields = ["code_societe"]

    def perform_create(self, serializer):
        last_id = station_station.objects.aggregate(max_id=Max('id'))["max_id"]
        next_id = (last_id + 1) if last_id else 1
        code_numero = str(next_id).zfill(4)

        today = date.today()
        code = f"UID{today.strftime('%d')}{today.strftime('%m')}{code_numero}"
        serializer.save(code=code)
        


class station_societeAPIView(FlexFieldsModelViewSet):
    queryset = station_station.objects.all().order_by('-id')
    serializer_class = Station_societeSerializer
    filterset_fields = ["code_societe"]
    search_fields = ['description', 'description']  
