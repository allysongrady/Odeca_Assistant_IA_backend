from rest_framework import serializers
from rest_flex_fields.serializers import FlexFieldsModelSerializer

from gestionUtilisateur.modules.admin_user.serialisers import J_AdminUserSerializer2

from .models import Commande
from nyakiriza_app.modules.fournisseur.serialisers import J_fournisseurSerializer
from nyakiriza_app.modules.statut_commande.serialisers import StatutCommandeSerializer
from nyakiriza_app.serialisers import TypeEquipementSerializer


class J_CommandeSerializer(FlexFieldsModelSerializer):
    fournisseur_id = serializers.PrimaryKeyRelatedField(read_only=True)
    statut_commande_id = serializers.PrimaryKeyRelatedField(read_only=True)
    type_equipement_id = serializers.PrimaryKeyRelatedField(read_only=True)
    utilisateur_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Commande
        fields = "__all__"
        expandable_fields = {
            "fournisseur_id": J_fournisseurSerializer,
            "statut_commande_id": StatutCommandeSerializer,
            "type_equipement_id": TypeEquipementSerializer,
            "utilisateur_id": J_AdminUserSerializer2,
        }


class I_CommandeSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = Commande
        fields = "__all__"
        
    
