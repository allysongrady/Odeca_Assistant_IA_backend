from rest_framework import serializers
from .models import syst_localite
from localisation_app.modules.syst_district.serialisers import syst_districtSerializers,F_syst_district_Serializer
from rest_flex_fields import FlexFieldsModelSerializer

class syst_localiteSerializers(serializers.ModelSerializer):
    district=syst_districtSerializers()
    class Meta:
        model=syst_localite
        fields="__all__"
        
class F_syst_localite_Serializer(FlexFieldsModelSerializer):
    district = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model = syst_localite
        fields="__all__" 
        expandable_fields = {
          'district': F_syst_district_Serializer,
          
          }    
        