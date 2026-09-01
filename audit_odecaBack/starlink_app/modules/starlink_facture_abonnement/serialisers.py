from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import starlink_facture_abonnement
from ..starlink_type_abonnement.serialisers import StarlinkTypeAbonnementSerializer


class I_starlink_facture_abonnementSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_facture_abonnement
        fields = '__all__'


class J_starlink_facture_abonnementSerializer(FlexFieldsModelSerializer):
    abonnement = serializers.SerializerMethodField()

    class Meta:
        model = starlink_facture_abonnement
        fields = ['id_facture_abonnement', 'facture_id', 'abonnement_id', 'quantite', 'periode', 'date_debut', 'date_fin', 'date_insertion', 'abonnement']
        expandable_fields = {
            'abonnement': (StarlinkTypeAbonnementSerializer, {'source': 'abonnement_id'})
        }

    def get_abonnement(self, obj):
        """Récupère les détails de l'abonnement si expand=abonnement est demandé"""
        if 'abonnement' in self.expanded_fields:
            from ..starlink_type_abonnement.models import StarlinkTypeAbonnement
            try:
                abonnement = StarlinkTypeAbonnement.objects.get(id=obj.abonnement_id)
                return StarlinkTypeAbonnementSerializer(abonnement).data
            except StarlinkTypeAbonnement.DoesNotExist:
                return None
        return None
