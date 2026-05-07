from rest_framework import serializers
from .models import starlink_facture_statut

class starlink_facture_statutSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_facture_statut
        fields = '__all__'

class Insertstarlink_facture_statutSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_facture_statut
        fields = "__all__"