from rest_framework import serializers
from .models import syst_communes
from localisation_app.modules.provinces.serialisers import provincesSerializers

class communesSerializers(serializers.ModelSerializer):
    PROVINCE_ID = provincesSerializers()
    class Meta:
        model=syst_communes
        fields="__all__"
        
        
class exclure_communesSerializers(serializers.ModelSerializer):
    PROVINCE_ID = provincesSerializers()
    class Meta:
        model=syst_communes
        exclude = ['POLYGON']
       
        
class insertcommunesSerializers(serializers.ModelSerializer):
    class Meta:
        model=syst_communes
        fields="__all__" 
        
  