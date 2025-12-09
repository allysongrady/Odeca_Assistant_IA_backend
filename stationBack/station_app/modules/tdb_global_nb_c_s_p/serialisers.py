from .models import tdb_global_nb_c_s_p
from rest_flex_fields import FlexFieldsModelSerializer
class I_tdb_global_nb_c_s_pSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=tdb_global_nb_c_s_p
        fields="__all__"