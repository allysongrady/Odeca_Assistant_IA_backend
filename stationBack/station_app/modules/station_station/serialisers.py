from .models import station_station
from rest_flex_fields import FlexFieldsModelSerializer
class I_station_stationSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=station_station
        fields="__all__"