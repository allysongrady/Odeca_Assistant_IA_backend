from rest_framework import serializers
from .models import societe_module
from gestionUtilisateur.modules.module_.serialisers import I_moduleSerializers
from rest_flex_fields.serializers import FlexFieldsModelSerializer

class I_societe_moduleSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=societe_module
        fields="__all__"
        
class J_societe_moduleSerializers(FlexFieldsModelSerializer):
    module_id = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model=societe_module
        fields="__all__"
        expandable_fields = {
          'module_id': I_moduleSerializers,         
          }
        