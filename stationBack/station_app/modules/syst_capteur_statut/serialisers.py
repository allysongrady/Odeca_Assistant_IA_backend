from .models import syst_capteur_statut
from rest_flex_fields import FlexFieldsModelSerializer
class I_syst_capteur_statutSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=syst_capteur_statut
        fields="__all__"