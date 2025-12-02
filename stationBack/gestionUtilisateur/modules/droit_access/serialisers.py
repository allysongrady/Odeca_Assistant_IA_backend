from .models import droit_access
from rest_framework import serializers
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from gestionUtilisateur.modules.module_.serialisers import I_moduleSerializers
from gestionUtilisateur.modules.module_route.serialisers import J_module_routeSerializers
from gestionUtilisateur.modules.admin_profil_user.serialisers import I_admin_profil_userSerializers
class I_droit_accessSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=droit_access
        fields="__all__"
class J_droit_accessSerializers(FlexFieldsModelSerializer):
    MODULE_ROUTE_ID = serializers.PrimaryKeyRelatedField(read_only=True)
    MODULE_ID = serializers.PrimaryKeyRelatedField(read_only=True)
    PROFIL_ID = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model=droit_access 
        fields="__all__"
        expandable_fields = {
          'MODULE_ROUTE_ID': J_module_routeSerializers,         
          'PROFIL_ID': I_admin_profil_userSerializers,         
          'MODULE_ID': I_moduleSerializers,         
          }