from rest_framework import serializers
from .models import syst_zones
from localisation_app.modules.communes.serialisers import communesSerializers

class zonesSerializers(serializers.ModelSerializer):
    # COMMUNE_ID=communesSerializers()
    class Meta:
        model=syst_zones
        fields="__all__"
class insertzonesSerializers(serializers.ModelSerializer):
    class Meta:
        model=syst_zones
        fields="__all__"
        
    
 
       