from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkAction

class J_StarlinkActionSerializer(FlexFieldsModelSerializer):
    """Serializer pour la lecture des actions Starlink"""
    
    class Meta:
        model = StarlinkAction
        fields = '__all__'

class I_StarlinkActionSerializer(FlexFieldsModelSerializer):
    """Serializer pour l'écriture des actions Starlink"""
    
    class Meta:
        model = StarlinkAction
        fields = '__all__'
        
    def validate_description(self, value):
        """Validation de la description"""
        if value and len(value.strip()) < 2:
            raise serializers.ValidationError("La description doit contenir au moins 2 caractères.")
        return value.strip() if value else value