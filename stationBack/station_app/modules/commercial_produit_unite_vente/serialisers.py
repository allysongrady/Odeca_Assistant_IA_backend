from .models import commercial_produit_unite_vente
from rest_flex_fields import FlexFieldsModelSerializer
class I_commercial_produit_unite_venteSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=commercial_produit_unite_vente
        fields="__all__"