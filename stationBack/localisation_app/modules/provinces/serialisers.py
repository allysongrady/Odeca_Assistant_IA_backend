from rest_framework import serializers
from .models import syst_provinces
from gestionUtilisateur.modules.syst_type_acteur.serialisers import syst_type_acteurSerializers

class provincesSerializers(serializers.ModelSerializer):
    class Meta:
        model=syst_provinces
        fields="__all__"