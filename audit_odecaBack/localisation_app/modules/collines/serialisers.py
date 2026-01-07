from rest_framework import serializers
from .models import syst_collines
from localisation_app.modules.zones.serialisers import zonesSerializers
class collinesSerializers(serializers.ModelSerializer):
    # ZONE_ID=zonesSerializers()
    class Meta:
        model=syst_collines
        fields="__all__"
        depth=1
 
class insertcollinesSerializers(serializers.ModelSerializer):
    
    class Meta:
        model=syst_collines
        fields="__all__"
 
       