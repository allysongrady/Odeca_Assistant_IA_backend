from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkStatutValidationPaiement


class J_StarlinkStatutValidationPaiementSerializer(FlexFieldsModelSerializer):
    """Serializer pour la lecture"""
    class Meta:
        model = StarlinkStatutValidationPaiement
        fields = '__all__'

# Alias pour compatibilité avec les imports existants
StarlinkStatutValidationPaiementSerializer = J_StarlinkStatutValidationPaiementSerializer


class I_StarlinkStatutValidationPaiementSerializer(serializers.ModelSerializer):
    """Serializer pour la création/modification"""
    class Meta:
        model = StarlinkStatutValidationPaiement
        fields = '__all__'
        extra_kwargs = {
            'id': {'read_only': True},
        }

    def validate_description(self, value):
        if value and len(value.strip()) < 2:
            raise serializers.ValidationError("La description doit contenir au moins 2 caractères.")
        return value.strip() if value else value
