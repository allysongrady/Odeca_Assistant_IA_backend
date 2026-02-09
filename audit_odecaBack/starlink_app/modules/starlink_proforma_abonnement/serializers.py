from rest_framework import serializers
from .models import starlink_proforma_abonnement


class StarlinkProformaAbonnementSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_proforma_abonnement
        fields = '__all__'
