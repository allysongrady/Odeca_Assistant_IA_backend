from rest_framework import serializers
from .models import starlink_facture_abonnement


class I_starlink_facture_abonnementSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_facture_abonnement
        fields = '__all__'


class J_starlink_facture_abonnementSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_facture_abonnement
        fields = ['id_facture_abonnement', 'facture_id', 'abonnement_id', 'quantite', 'periode', 'date_debut', 'date_fin', 'date_insertion']
