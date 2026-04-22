from rest_framework import serializers
from .models import *
from localisation_app.modules.communes.serialisers import *

class zonesSerializers(serializers.ModelSerializer):
    # COMMUNE_ID=communesSerializers()
    class Meta:
        model=syst_zones
        fields="__all__"
class insertzonesSerializers(serializers.ModelSerializer):
    class Meta:
        model=syst_zones
        fields="__all__"

class zones_oldSerializers(serializers.ModelSerializer):
    # COMMUNE_ID=communesSerializers()
    class Meta:
        model=syst_zones_old
        fields="__all__"
class insertzones_oldSerializers(serializers.ModelSerializer):
    class Meta:
        model=syst_zones_old
        fields="__all__"
        
    
 
       