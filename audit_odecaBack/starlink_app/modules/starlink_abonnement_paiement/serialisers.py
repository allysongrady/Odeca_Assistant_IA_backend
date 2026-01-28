from rest_framework import serializers
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from .models import starlink_abonnement_paiement
from ..starlink_client.serialisers import J_StarlinkClientSerializer
from ..starlink_client_kit_abonnement.serialisers import StarlinkClientKitAbonnementSerializer
from ..starlink_echeance.serialisers import StarlinkEcheanceSerializer
from gestionUtilisateur.modules.admin_user.serialisers import I_AdminUserSerializer2


class StarlinkAbonnementPaiementSerializer(FlexFieldsModelSerializer):
    """Serializer pour la lecture des paiements avec expandable fields"""
    
    # Champs en lecture seule pour afficher les IDs
    client_id = serializers.PrimaryKeyRelatedField(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(read_only=True)
    client_kit_abonnement_id = serializers.PrimaryKeyRelatedField(read_only=True)
    echeance_id = serializers.PrimaryKeyRelatedField(read_only=True)
    
    class Meta:
        model = starlink_abonnement_paiement
        fields = '__all__'
        expandable_fields = {
            'client_id': J_StarlinkClientSerializer,
            'user_id': I_AdminUserSerializer2,
            'client_kit_abonnement_id': StarlinkClientKitAbonnementSerializer,
            'echeance_id': StarlinkEcheanceSerializer,
        }


class CreateStarlinkAbonnementPaiementSerializer(serializers.ModelSerializer):
    """Serializer pour la création des paiements"""
    
    class Meta:
        model = starlink_abonnement_paiement
        fields = [
            'client_id',
            'code_client',
            'montant',
            'path',
            'commentaire',
            'user_id',
            'client_kit_abonnement_id',
            'echeance_id'
        ]


class UpdateStarlinkAbonnementPaiementSerializer(serializers.ModelSerializer):
    """Serializer pour la mise à jour des paiements"""
    
    class Meta:
        model = starlink_abonnement_paiement
        fields = [
            'client_id',
            'client_id.type_client',
            'code_client',
            'montant',
            'path',
            'commentaire',
            'user_id',
            'user_id.profil_id',
            'client_kit_abonnement_id',
            'client_kit_abonnement_id.type_kit',
            'client_kit_abonnement_id.type_kit.type_client',
            'client_kit_abonnement_id.type_abonnement',
            'client_kit_abonnement_id.client_id',
            'client_kit_abonnement_id.client_id.type_client',
            'echeance_id'
        ]


class SimpleStarlinkAbonnementPaiementSerializer(serializers.ModelSerializer):
    """Serializer simple pour les réponses rapides"""
    
    class Meta:
        model = starlink_abonnement_paiement
        fields = '__all__'