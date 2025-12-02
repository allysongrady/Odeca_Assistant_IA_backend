from .models import syst_pays
from rest_flex_fields import FlexFieldsModelSerializer

class I_syst_paysSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=syst_pays
        fields="__all__"