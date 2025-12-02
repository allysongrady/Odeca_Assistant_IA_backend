from .models import droit_access
from rest_framework import serializers
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from gestionUtilisateur.modules.module_.serialisers import I_moduleSerializers
from localisation_app.modules.syst_fonction.serialisers import I_SystFonctionSerializer
from gestionUtilisateur.modules.module_route.serialisers import J_module_routeSerializers
from gestionUtilisateur.modules.admin_profil_user.serialisers import I_admin_profil_userSerializers
class I_droit_accessSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=droit_access
        fields="__all__"
        
class J_droit_accessSerializers(FlexFieldsModelSerializer):
    module_route_id = serializers.PrimaryKeyRelatedField(read_only=True)
    module_id = serializers.PrimaryKeyRelatedField(read_only=True)
    profil_id = serializers.PrimaryKeyRelatedField(read_only=True)
    fonction_id = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model=droit_access 
        fields="__all__"
        expandable_fields = {
          'module_route_id': J_module_routeSerializers,         
          'profil_id': I_admin_profil_userSerializers,         
          'module_id': I_moduleSerializers,         
          'fonction_id': I_SystFonctionSerializer,         
          }