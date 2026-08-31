from rest_framework import serializers
from .models import starlink_facture_autre_frais


class I_starlink_facture_autre_fraisSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_facture_autre_frais
        fields = '__all__'


class J_starlink_facture_autre_fraisSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_facture_autre_frais
        fields = ['id', 'autre_frais_id', 'facture_id', 'montant']
