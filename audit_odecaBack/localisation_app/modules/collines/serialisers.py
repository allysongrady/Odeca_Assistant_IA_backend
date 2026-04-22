from rest_framework import serializers
from .models import *
from localisation_app.modules.zones.serialisers import *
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
        
class collines_oldSerializers(serializers.ModelSerializer):
    # ZONE_ID=zonesSerializers()
    class Meta:
        model=syst_collines_old
        fields="__all__"
        depth=1
 
class insertcollines_oldSerializers(serializers.ModelSerializer):
    
    class Meta:
        model=syst_collines_old
        fields="__all__"
 
       