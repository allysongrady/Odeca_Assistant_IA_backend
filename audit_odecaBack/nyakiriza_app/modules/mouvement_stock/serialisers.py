from rest_framework import serializers
from rest_flex_fields.serializers import FlexFieldsModelSerializer

from .models import MouvementStock
from nyakiriza_app.modules.commande.serialisers import J_CommandeSerializer
from gestionUtilisateur.modules.admin_user.serialisers import I_AdminUserSerializer2
from starlink_app.modules.starlink_type_mouvement.models import starlink_type_mouvement
from starlink_app.modules.starlink_type_mouvement.serialisers import (
    I_starlink_type_mouvementSerializer,
)
from nyakiriza_app.serialisers import (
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
            "type_mouvement_id": I_starlink_type_mouvementSerializer,
            "utilisateur_id": I_AdminUserSerializer2,
        }


class I_MouvementStockSerializer(FlexFieldsModelSerializer):
    type_mouvement_id = serializers.PrimaryKeyRelatedField(
        queryset=starlink_type_mouvement.objects.all()
    )

    class Meta:
        model = MouvementStock
        fields = "__all__"


class SortieStockAvecEquipementSerializer(serializers.Serializer):
    """Serializer pour la sortie avec affectation d'équipement"""
    equipement_id = serializers.IntegerField(required=True)
    statut_id = serializers.IntegerField(required=True)
    type_mouvement_id = serializers.IntegerField(required=True)
    observation = serializers.CharField(required=False, allow_blank=True)


class SortieStockBulkSerializer(serializers.Serializer):
    """Serializer pour la sortie de stock en masse"""
    type_equipement_id = serializers.IntegerField(required=True)
    list_equipement = serializers.ListField(
        child=serializers.IntegerField(),
        required=False,
        allow_empty=False,
        min_length=1,
        error_messages={
            'min_length': 'La liste list_equipement doit contenir au moins 1 équipement.',
            'empty': 'La liste list_equipement ne doit pas être vide. Envoyez les IDs des équipements, ex: "list_equipement": [1, 2, 3].',
            'not_a_list': 'list_equipement doit être une liste d\'IDs d\'équipements. Ex: "list_equipement": [1, 2, 3].',
        },
    )
    equipement_id = serializers.IntegerField(required=False, write_only=True)
    type_mouvement_id = serializers.IntegerField(required=True)
    quantite_ajoute = serializers.IntegerField(required=True)
    date_modification = serializers.DateField(required=False, allow_null=True)
    utilisateur_id = serializers.IntegerField(required=True)
    observation = serializers.CharField(required=False, allow_blank=True, default='')
    statut_id = serializers.IntegerField(required=False, default=2)

    def validate(self, attrs):
        list_equipement = attrs.get('list_equipement')
        equipement_id = attrs.get('equipement_id')
        if (not list_equipement) and equipement_id is not None:
            attrs['list_equipement'] = [equipement_id]
        if not attrs.get('list_equipement'):
            raise serializers.ValidationError({
                'list_equipement': 'list_equipement est requis. Envoyez une liste d\'IDs d\'équipements, ex: "list_equipement": [1, 2, 3].'
            })
        return attrs
