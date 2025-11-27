from rest_framework import serializers
from .models import syst_sous_prefecture
from localisation_app.modules.syst_prefecture.serialisers import syst_prefectureSerializers,F_syst_prefecture_Serializer
from rest_flex_fields import FlexFieldsModelSerializer

class syst_sous_prefectureSerializers(serializers.ModelSerializer):
    prefecture=syst_prefectureSerializers()
    class Meta:
        model=syst_sous_prefecture
        fields="__all__"
        
class F_syst_sous_prefecture_Serializer(FlexFieldsModelSerializer):
    prefecture = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model = syst_sous_prefecture
        fields="__all__" 
        expandable_fields = {
          'prefecture': F_syst_prefecture_Serializer,
          
          } 
           