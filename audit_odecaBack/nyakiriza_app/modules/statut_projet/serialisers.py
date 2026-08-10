from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import statut_projet

class J_statut_projetSerializer(FlexFieldsModelSerializer):
    """Serializer pour la lecture avec relations"""
    class Meta:
        model = statut_projet
        fields = '__all__'

class I_statut_projetSerializer(serializers.ModelSerializer):
    """Serializer pour la création/modification"""
    class Meta:
        model = statut_projet
        fields = '__all__'
        extra_kwargs = {
            'id': {'read_only': True},
        }
