"""Serializers pour l'historique des paiements."""
from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkHistoriquePaiement
from gestionUtilisateur.models import admin_user


class UserSimpleSerializer(serializers.ModelSerializer):
    """Serializer simple pour l'utilisateur."""
    class Meta:
        model = admin_user
        fields = ['admin_id', 'nom', 'prenom', 'log_in', 'email_pro']


class StarlinkHistoriquePaiementSerializer(FlexFieldsModelSerializer):
    """Serializer complet pour l'historique des paiements."""
    action_display = serializers.CharField(
        source='get_action_display',
        read_only=True
    )
    modifications = serializers.SerializerMethodField()

    class Meta:
        model = StarlinkHistoriquePaiement
        fields = [
            'id',
            'date_action',
            'paiement_id',
            'action',
            'action_display',
            'user_id',
            'donnees_avant',
            'donnees_apres',
            'commentaire_action',
            'montant_avant',
            'montant_apres',
            'statut_avant',
            'statut_apres',
            'num_facture',
            'modifications',
        ]
        read_only_fields = ['id', 'date_action']

        # Configuration des expands
        expandable_fields = {
            'paiement_id': (
                'starlink_app.modules.starlink_abonnement_paiement.'
                'serialisers.StarlinkAbonnementPaiementSerializer',
                {'source': 'paiement_id', 'read_only': True}
            ),
            'user_id': (
                UserSimpleSerializer,
                {'source': 'user_id', 'read_only': True}
            ),
        }

    def get_modifications(self, obj):
        """Retourne les modifications effectuées."""
        return obj.get_modifications()
