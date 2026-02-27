from rest_framework import serializers
from .models import starlink_achivage_type_document

class starlink_achivage_type_documentSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_achivage_type_document
        fields = '__all__'

class Insertstarlink_achivage_type_documentSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_achivage_type_document
        fields = "__all__"