from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import LogistiqueVehicule


class LogistiqueVehiculeSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = LogistiqueVehicule
        fields = '__all__'


class InsertLogistiqueVehiculeSerializer(serializers.ModelSerializer):
    class Meta:
        model = LogistiqueVehicule
        fields = '__all__'
