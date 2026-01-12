from rest_framework import serializers
from .models import module_route
from gestionUtilisateur.modules.module.serialisers import moduleSerializers

class module_routeSerializers(serializers.ModelSerializer):
    class Meta:
        model=module_route
        fields="__all__"
class jointuremodule_routeSerializers(serializers.ModelSerializer):
    module_id=moduleSerializers()
    class Meta:
        model=module_route
        fields="__all__"


      