from rest_framework import serializers
from .models import historique_consommation
from rest_flex_fields.serializers import FlexFieldsModelSerializer

class J_historique_consommationSerializer(FlexFieldsModelSerializer):
 
    class Meta:
        model = historique_consommation
        fields = '__all__'
        

class I_historique_consommationSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = historique_consommation
        fields = "__all__"