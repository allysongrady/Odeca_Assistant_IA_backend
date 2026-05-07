from rest_framework import serializers
from .models import starlink_facture_type

class starlink_facture_typeSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_facture_type
        fields = '__all__'

class Insertstarlink_facture_typeSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_facture_type
        fields = "__all__"