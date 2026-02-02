from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkCanaux

class J_StarlinkCanauxSerializer(FlexFieldsModelSerializer):
    """Serializer pour la lecture des canaux Starlink"""
    
    class Meta:
        model = StarlinkCanaux
        fields = '__all__'

class I_StarlinkCanauxSerializer(FlexFieldsModelSerializer):
    """Serializer pour l'écriture des canaux Starlink"""
    
    class Meta:
        model = StarlinkCanaux
        fields = '__all__'
        
    def validate_description(self, value):
        """Validation de la description"""
        if value and len(value.strip()) < 2:
            raise serializers.ValidationError("La description doit contenir au moins 2 caractères.")
        return value.strip() if value else value