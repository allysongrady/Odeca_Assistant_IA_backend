from rest_framework import serializers
from .models import StarlinkEcheance


class StarlinkEcheanceSerializer(serializers.ModelSerializer):
    """Serializer pour la lecture des échéances"""
    
    class Meta:
        model = StarlinkEcheance
        fields = '__all__'


class CreateStarlinkEcheanceSerializer(serializers.ModelSerializer):
    """Serializer pour la création des échéances"""
    
    class Meta:
        model = StarlinkEcheance
        fields = ['description']


class UpdateStarlinkEcheanceSerializer(serializers.ModelSerializer):
    """Serializer pour la mise à jour des échéances"""
    
    class Meta:
        model = StarlinkEcheance
        fields = ['description']