from .models import station_devise
from rest_flex_fields import FlexFieldsModelSerializer
class I_station_deviseSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=station_devise
        fields="__all__"