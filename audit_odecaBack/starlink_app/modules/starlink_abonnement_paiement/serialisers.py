from rest_framework import serializers
from rest_flex_fields.serializers import FlexFieldsModelSerializer

from starlink_app.modules.starlink_recouvrement.serialisers import StarlinkRecouvrementSerializer
from .models import starlink_abonnement_paiement
from ..starlink_statut_validation_paiement.serialisers import StarlinkStatutValidationPaiementSerializer
from ..starlink_client.serialisers import J_StarlinkClientSerializer
from ..starlink_client_kit_abonnement.serialisers import StarlinkClientKitAbonnementSerializer
from ..starlink_echeance.serialisers import I_StarlinkEcheanceSerializer
from ..starlink_facture.serialisers import J_starlink_factureSerializer
from ..starlink_type_abonnement.serialisers import StarlinkTypeAbonnementSerializer
from gestionUtilisateur.modules.admin_user.serialisers import I_AdminUserSerializer2


class StarlinkAbonnementPaiementSerializer(FlexFieldsModelSerializer):
    """Serializer pour la lecture des paiements avec expandable fields"""

    client_id = serializers.PrimaryKeyRelatedField(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(read_only=True)
    client_kit_abonnement_id = serializers.PrimaryKeyRelatedField(read_only=True)
    echeance_id = serializers.PrimaryKeyRelatedField(read_only=True)
    statut_validation_paiement_id = serializers.PrimaryKeyRelatedField(read_only=True)
    facture_id = serializers.PrimaryKeyRelatedField(read_only=True)
    type_abonnement_id = serializers.PrimaryKeyRelatedField(read_only=True)
    recouvrement_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = starlink_abonnement_paiement
        fields = '__all__'
        expandable_fields = {
            'client_id': J_StarlinkClientSerializer,
            'user_id': I_AdminUserSerializer2,
            'client_kit_abonnement_id': StarlinkClientKitAbonnementSerializer,
            'echeance_id': I_StarlinkEcheanceSerializer,
            'statut_validation_paiement_id': StarlinkStatutValidationPaiementSerializer,
            'facture_id': J_starlink_factureSerializer,
            'type_abonnement_id': StarlinkTypeAbonnementSerializer,
            'recouvrement_id': StarlinkRecouvrementSerializer,
        }


class CreateStarlinkAbonnementPaiementSerializer(serializers.ModelSerializer):
    """Serializer pour la création des paiements avec upload de document"""

    document = serializers.FileField(
        required=False,
        write_only=True,
        help_text="Document justificatif du paiement (PDF, image, etc.). Le fichier sera sauvegardé dans /media/paiements/ et le chemin stocké dans 'path'"
    )

    class Meta:
        model = starlink_abonnement_paiement
        fields = [
            'client_id',
            'code_client',
            'type_abonnement_id',
            'montant',
            'document',
            'commentaire',
            'user_id',
            'client_kit_abonnement_id',
            'echeance_id',
            'statut_validation_paiement_id',
            'source',
            'num_facture',
            'facture_id',
            'recouvrement_id',
        ]

    def create(self, validated_data):
        # Supprimer le champ document des données validées car il est géré dans la vue
        validated_data.pop('document', None)
        return super().create(validated_data)


class UpdateStarlinkAbonnementPaiementSerializer(serializers.ModelSerializer):
    """Serializer pour la mise à jour des paiements avec upload de document"""

    document = serializers.FileField(
        required=False,
        write_only=True,
        help_text="Document justificatif du paiement (PDF, image, etc.). Le fichier sera sauvegardé dans /media/paiements/ et le chemin stocké dans 'path'"
    )

    class Meta:
        model = starlink_abonnement_paiement
        fields = [
            'client_id',
            'code_client',
            'type_abonnement_id',
            'montant',
            'document',
            'commentaire',
            'user_id',
            'client_kit_abonnement_id',
            'echeance_id',
            'statut_validation_paiement_id',
            'source',
            'num_facture',
            'facture_id',
            'recouvrement_id',
        ]

    def update(self, instance, validated_data):
        # Supprimer le champ document des données validées car il est géré dans la vue
        validated_data.pop('document', None)
        return super().update(instance, validated_data)


class SimpleStarlinkAbonnementPaiementSerializer(serializers.ModelSerializer):
    """Serializer simple pour les réponses rapides"""

    class Meta:
        model = starlink_abonnement_paiement
        fields = '__all__'
