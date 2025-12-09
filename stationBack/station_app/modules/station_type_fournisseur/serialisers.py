from .models import station_type_fournisseur
from rest_flex_fields import FlexFieldsModelSerializer
class I_station_type_fournisseurSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=station_type_fournisseur
        fields="__all__"