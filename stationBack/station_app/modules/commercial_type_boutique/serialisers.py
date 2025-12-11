from .models import commercial_type_boutique
from rest_flex_fields import FlexFieldsModelSerializer
class I_commercial_type_boutiqueSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=commercial_type_boutique
        fields="__all__"