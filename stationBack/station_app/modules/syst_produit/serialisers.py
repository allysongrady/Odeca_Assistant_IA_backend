from .models import syst_produit
from rest_flex_fields import FlexFieldsModelSerializer
class I_syst_produitSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=syst_produit
        fields="__all__"