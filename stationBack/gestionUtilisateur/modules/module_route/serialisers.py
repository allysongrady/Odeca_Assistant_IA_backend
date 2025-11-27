from rest_framework import serializers
from .models import module_route
from gestionUtilisateur.modules.module_.serialisers import moduleSerializers

class module_routeSerializers(serializers.ModelSerializer):
    class Meta:
        model=module_route
        fields="__all__"
class jointuremodule_routeSerializers(serializers.ModelSerializer):
    MODULE_ID=moduleSerializers()
    class Meta:
        model=module_route
        fields="__all__"


      