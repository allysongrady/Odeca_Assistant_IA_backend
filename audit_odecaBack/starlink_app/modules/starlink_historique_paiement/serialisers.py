from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkHistoriquePaiement
from gestionUtilisateur.models import admin_user


class UserSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = admin_user
        fields = ['admin_id', 'nom', 'prenom', 'log_in', 'email_pro']


class StarlinkHistoriquePaiementSerializer(FlexFieldsModelSerializer):
    """Serializer avec user_id et paiement_id expandés par défaut"""
    user_id = UserSimpleSerializer(read_only=True)

    class Meta:
        model = StarlinkHistoriquePaiement
        fields = '__all__'
        expandable_fields = {
            'paiement_id': (
                'starlink_app.modules.starlink_abonnement_paiement'
                '.serialisers.StarlinkAbonnementPaiementSerializer',
                {'source': 'paiement_id', 'read_only': True}
            ),
        }
