from rest_framework import serializers
from rest_flex_fields.serializers import FlexFieldsModelSerializer

from .models import MouvementStock
from nyakiriza_app.modules.commande.serialisers import J_CommandeSerializer
from gestionUtilisateur.modules.admin_user.serialisers import I_AdminUserSerializer2
from nyakiriza_app.serialisers import (
    TypeMouvementSerializer,
    TypeEquipementSerializer
)


class J_MouvementStockSerializer(FlexFieldsModelSerializer):
    type_equipement_id = serializers.PrimaryKeyRelatedField(read_only=True)
    commande_id = serializers.PrimaryKeyRelatedField(read_only=True)
    type_mouvement_id = serializers.PrimaryKeyRelatedField(read_only=True)
    utilisateur_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = MouvementStock
        fields = "__all__"
        expandable_fields = {
            "type_equipement_id": TypeEquipementSerializer,
            "commande_id": J_CommandeSerializer,
            "type_mouvement_id": TypeMouvementSerializer,
            "utilisateur_id": I_AdminUserSerializer2,
        }


class I_MouvementStockSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MouvementStock
        fields = "__all__"


class SortieStockAvecEquipementSerializer(serializers.Serializer):
    """Serializer pour la sortie avec affectation d'équipement"""
    equipement_id = serializers.IntegerField(required=True)
    statut_id = serializers.IntegerField(required=True)
    observation = serializers.CharField(required=False, allow_blank=True)


class SortieStockBulkSerializer(serializers.Serializer):
    """Serializer pour la sortie de stock en masse"""
    type_equipement_id = serializers.IntegerField(required=True)
    list_equipement = serializers.ListField(
        child=serializers.IntegerField(),
        required=True,
        min_length=1,
    )
    type_mouvement_id = serializers.IntegerField(required=True)
    quantite_ajoute = serializers.IntegerField(required=True)
    date_modification = serializers.DateField(required=False, allow_null=True)
    utilisateur_id = serializers.IntegerField(required=True)
    observation = serializers.CharField(required=False, allow_blank=True, default='')
    statut_id = serializers.IntegerField(required=False, default=2)
