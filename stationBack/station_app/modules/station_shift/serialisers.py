from .models import station_shift
from rest_flex_fields import FlexFieldsModelSerializer
class I_station_shiftSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=station_shift
        fields="__all__"