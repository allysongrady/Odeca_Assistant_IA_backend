from .models import commercial_commande_acha_type_depense
from rest_flex_fields import FlexFieldsModelSerializer
class I_commercial_commande_acha_type_depenseSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=commercial_commande_acha_type_depense
        fields="__all__"