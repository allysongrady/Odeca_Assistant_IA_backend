from rest_framework import serializers
from .models import cafe_region
from localisation_app.modules.provinces.models import syst_provinces
from localisation_app.modules.provinces.serialisers import provincesSerializers

class cafe_regionSerializers(serializers.ModelSerializer):
    # region_commune = serializers.StringRelatedField(many=True)
    # province = serializers.SerializerMethodField()
    class Meta:
        model=cafe_region
        fields = ["REGION_ID","REGION_DESCR","LATITUDE","COULEUR","LONGITUDE"]
    
class I_cafe_regionSerializers(serializers.ModelSerializer):
    class Meta:
        model=cafe_region
        fields="__all__"