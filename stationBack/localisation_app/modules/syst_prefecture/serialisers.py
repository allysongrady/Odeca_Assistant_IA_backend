from rest_framework import serializers
from .models import syst_prefecture
from localisation_app.modules.syst_region.serialisers import syst_regionSerializers,I_syst_region_Serializer
from rest_flex_fields import FlexFieldsModelSerializer

class syst_prefectureSerializers(serializers.ModelSerializer):
    region=syst_regionSerializers()
    class Meta:
        model=syst_prefecture
        fields="__all__"
        
class I_syst_prefectureSerializers(serializers.ModelSerializer):
    class Meta:
        model=syst_prefecture
        fields="__all__"
        

class F_syst_prefecture_Serializer(FlexFieldsModelSerializer):
    region = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model = syst_prefecture
        fields="__all__" 
        expandable_fields = {
          'region': I_syst_region_Serializer,
          
          }   
        