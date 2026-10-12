from rest_framework import serializers
from .models import starlink_facture_echeance
from ..starlink_echeance.serialisers import I_StarlinkEcheanceSerializer


class StarlinkFactureEcheanceSerializer(serializers.ModelSerializer):
    echeance = I_StarlinkEcheanceSerializer(source="echeance_id", read_only=True)

    class Meta:
        model = starlink_facture_echeance
        fields = ["id", "facture_id", "echeance_id", "echeance"]
