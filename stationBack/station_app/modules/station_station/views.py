from datetime import date
from django.db.models import Max
from .models import station_station
from .serialisers import I_station_stationSerializers
from rest_framework.exceptions import ValidationError
from rest_flex_fields.views import FlexFieldsModelViewSet
from mixin import DynamicExpandMixin,CustomPagination

class station_stationAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = station_station.objects.all().order_by('-id')
    serializer_class = I_station_stationSerializers
    pagination_class=CustomPagination
    filterset_fields = ["code_societe"]

    def perform_create(self, serializer):
        last_id = station_station.objects.aggregate(max_id=Max('id'))["max_id"]
        next_id = (last_id + 1) if last_id else 1
        code_numero = str(next_id).zfill(4)

        today = date.today()
        code = f"UID{today.strftime('%d')}{today.strftime('%m')}{code_numero}"
        serializer.save(code=code)