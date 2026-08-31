from rest_framework import serializers
from .models import starlink_facture_kit


class I_starlink_facture_kitSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_facture_kit
        fields = '__all__'


class J_starlink_facture_kitSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_facture_kit
        fields = ['id_facture_kit', 'facture_id', 'kit_id', 'quantite', 'date_insertion']
