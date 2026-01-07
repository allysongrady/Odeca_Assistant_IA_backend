from rest_framework import serializers
from .models import *
from localisation_app.modules.provinces.serialisers import provincesSerializers
from localisation_app.modules.communes.serialisers import insertcommunesSerializers
from localisation_app.modules.zones.serialisers import insertzonesSerializers
from cafe_app.modules.cafe_cafeiculteur.serialisers import insertcafe_cafeiculteurSerializers as i_cafeiculteur

class j_CafeiculteurChamps_Serializers(serializers.ModelSerializer):
    CAFEICULTEUR_ID=i_cafeiculteur()
    PROVINCE_ID=provincesSerializers()
    COMMUNE_ID=insertcommunesSerializers()
    ZONE_ID=insertzonesSerializers()
    class Meta:
        model=CafeiculteurChamps
        fields="__all__"
 
class i_CafeiculteurChamps_Serializers(serializers.ModelSerializer):
    class Meta:
        model=CafeiculteurChamps
        fields="__all__"
       
#==========================================================================
#==========================================================================
#==========================================================================
#==========================================================================
class j_CafeiculteurChamps22_Serializers(serializers.ModelSerializer):
    CAFEICULTEUR_ID=i_cafeiculteur()
    PROVINCE_ID=provincesSerializers()
    COMMUNE_ID=insertcommunesSerializers()
    ZONE_ID=insertzonesSerializers()
    class Meta:
        model=CafeiculteurChamps22
        fields="__all__"
 
class i_CafeiculteurChamps22_Serializers(serializers.ModelSerializer):
    class Meta:
        model=CafeiculteurChamps22
        fields="__all__"
       
