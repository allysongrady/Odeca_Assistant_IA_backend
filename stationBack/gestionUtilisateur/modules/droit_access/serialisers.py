from rest_framework import serializers
from .models import droit_access
from gestionUtilisateur.modules.module_.serialisers import moduleSerializers
from gestionUtilisateur.modules.admin_profil_user.serialisers import admin_profil_userSerializers
from gestionUtilisateur.modules.module_route.serialisers import jointuremodule_routeSerializers
from localisation_app.modules.syst_fonction.serialisers import I_SystFonctionSerializer

class droit_accessSerializers(serializers.ModelSerializer):
    class Meta:
        model=droit_access
        fields="__all__"
class jointuredroit_accessSerializers(serializers.ModelSerializer):
    MODULE_ROUTE_ID=jointuremodule_routeSerializers()
    MODULE_ID=moduleSerializers()
    PROFIL_ID=admin_profil_userSerializers()
    POSTE_ID=I_SystFonctionSerializer()
    class Meta:
        model=droit_access 
        fields="__all__"