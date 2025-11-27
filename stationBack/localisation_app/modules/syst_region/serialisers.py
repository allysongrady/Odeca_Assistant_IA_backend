from rest_framework import serializers
from .models import syst_region
from rest_flex_fields import FlexFieldsModelSerializer

class syst_regionSerializers(serializers.ModelSerializer):
    class Meta:
        model=syst_region
        fields="__all__"
        
class I_syst_region_Serializer(FlexFieldsModelSerializer):
    class Meta:
        model = syst_region
        fields="__all__"    
        