from rest_framework import serializers
from .models import module_route
from gestionUtilisateur.modules.module_.serialisers import I_moduleSerializers
from rest_flex_fields.serializers import FlexFieldsModelSerializer

class I_module_routeSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=module_route
        fields="__all__"
        
class J_module_routeSerializers(FlexFieldsModelSerializer):
    MODULE_ID = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model=module_route
        fields="__all__"
        expandable_fields = {
          'MODULE_ID': I_moduleSerializers,         
          }
        