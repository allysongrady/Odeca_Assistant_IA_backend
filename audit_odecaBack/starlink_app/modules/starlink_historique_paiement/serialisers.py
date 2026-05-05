"""Serializers pour l'historique des paiements."""
from rest_framework import serializers
from .models import StarlinkHistoriquePaiement
from gestionUtilisateur.models import admin_user


class UserSimpleSerializer(serializers.ModelSerializer):
    """Serializer simple pour l'utilisateur."""
    class Meta:
        model = admin_user
        fields = ['admin_id', 'nom', 'prenom', 'log_in', 'email_pro']


class StarlinkHistoriquePaiementSerializer(serializers.ModelSerializer):
    """Serializer complet pour l'historique des paiements."""
    user_id = UserSimpleSerializer(read_only=True)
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
            'modifications',
        ]
        read_only_fields = ['id', 'date_action']

    def get_modifications(self, obj):
        """Retourne les modifications effectuées."""
        return obj.get_modifications()
