from rest_framework import serializers
from .models import *
from localisation_app.modules.provinces.serialisers import *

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

class communes_oldSerializers(serializers.ModelSerializer):
    PROVINCE_ID = provinces_oldSerializers()
    class Meta:
        model=syst_communes_old
        fields="__all__"
        
        
class exclure_communes_oldSerializers(serializers.ModelSerializer):
    PROVINCE_ID = provinces_oldSerializers()
    class Meta:
        model=syst_communes_old
        exclude = ['POLYGON']
       
        
class insertcommunes_oldSerializers(serializers.ModelSerializer):
    class Meta:
        model=syst_communes_old 
        fields="__all__" 
        
  