from .models import tdb_global_qte_stock
from rest_flex_fields import FlexFieldsModelSerializer
class I_tdb_global_qte_stockSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=tdb_global_qte_stock
        fields="__all__"