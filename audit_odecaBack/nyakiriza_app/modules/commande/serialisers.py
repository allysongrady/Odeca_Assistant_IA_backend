from rest_framework import serializers
from rest_flex_fields.serializers import FlexFieldsModelSerializer

from .models import Commande
from nyakiriza_app.modules.fournisseur.serialisers import J_fournisseurSerializer
from nyakiriza_app.modules.statut_commande.serialisers import StatutCommandeSerializer
from nyakiriza_app.serialisers import TypeEquipementSerializer


class J_CommandeSerializer(FlexFieldsModelSerializer):
    fournisseur_id = serializers.PrimaryKeyRelatedField(read_only=True)
    statut_commande_id = serializers.PrimaryKeyRelatedField(read_only=True)
    type_equipement_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Commande
        fields = "__all__"
        expandable_fields = {
            "fournisseur_id": J_fournisseurSerializer,
            "statut_commande_id": StatutCommandeSerializer,
            "type_equipement_id": TypeEquipementSerializer,
        }


class I_CommandeSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = Commande
        fields = "__all__"
        
    def create(self, validated_data):
        # Créer la commande sans référence
        commande = Commande.objects.create(**validated_data)
        
        # Générer la référence
        code_type = commande.type_equipement_id.code if commande.type_equipement_id else "GEN"
        date_str = commande.date_commande.strftime("%Y%m%d")
        commande.reference = f"CMD-{code_type}-{date_str}-{str(commande.commande_id).zfill(3)}"
        commande.save(update_fields=['reference'])
        
        return commande
