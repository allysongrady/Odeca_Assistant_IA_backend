from .models import societe_societe
from rest_framework import serializers
from adrf import serializers as serializer
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from localisation_app.modules.syst_pays.serialisers import I_syst_paysSerializers

class I_societe_societeSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=societe_societe
        fields="__all__"
        
class J_societe_societeSerializers(FlexFieldsModelSerializer):
    pays_id = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model=societe_societe
        fields="__all__"
        expandable_fields = {
          'pays_id': I_syst_paysSerializers,         
          }
        