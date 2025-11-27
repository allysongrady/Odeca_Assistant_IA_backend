from rest_framework import serializers
from .models import syst_district
from localisation_app.modules.syst_sous_prefecture.serialisers import syst_sous_prefectureSerializers,F_syst_sous_prefecture_Serializer
from rest_flex_fields import FlexFieldsModelSerializer

class syst_districtSerializers(serializers.ModelSerializer):
    sous_prefecture=syst_sous_prefectureSerializers()
    class Meta:
        model=syst_district
        fields="__all__"
        
class F_syst_district_Serializer(FlexFieldsModelSerializer):
    sous_prefecture = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model = syst_district
        fields="__all__" 
        expandable_fields = {
          'sous_prefecture': F_syst_sous_prefecture_Serializer,
          
          } 
        