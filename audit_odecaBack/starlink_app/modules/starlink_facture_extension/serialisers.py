from rest_framework import serializers
from .models import starlink_facture_extension


class I_starlink_facture_extensionSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_facture_extension
        fields = '__all__'


class J_starlink_facture_extensionSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_facture_extension
        fields = ['id', 'materiel_id', 'facture_id', 'montant', 'quantite']
