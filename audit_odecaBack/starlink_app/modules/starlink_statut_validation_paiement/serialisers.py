from rest_framework import serializers
from .models import StarlinkStatutValidationPaiement


class StarlinkStatutValidationPaiementSerializer(serializers.ModelSerializer):
    """Serializer pour les statuts de validation de paiement"""
    
    class Meta:
        model = StarlinkStatutValidationPaiement
        fields = '__all__'