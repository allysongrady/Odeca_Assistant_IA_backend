from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkDeclarationHistorique
from ..starlink_declaration.serialisers import J_StarlinkDeclarationSerializer
from ..starlink_declaration_statut.serialisers import J_StarlinkDeclarationStatutSerializer
from gestionUtilisateur.modules.admin_user.serialisers import J_AdminUserSerializer2

class J_StarlinkDeclarationHistoriqueSerializer(FlexFieldsModelSerializer):
    statut_id = J_StarlinkDeclarationStatutSerializer(read_only=True)
    declaration_id = J_StarlinkDeclarationSerializer(read_only=True)
    user_id = J_AdminUserSerializer2(read_only=True)

    class Meta:
        model = StarlinkDeclarationHistorique
        fields = '__all__'
        expandable_fields = {
            'statut_id': J_StarlinkDeclarationStatutSerializer,
            'declaration_id': J_StarlinkDeclarationSerializer,
            'user_id': J_AdminUserSerializer2,
        }

class I_StarlinkDeclarationHistoriqueSerializer(serializers.ModelSerializer):
    class Meta:
        model = StarlinkDeclarationHistorique
        fields = '__all__'
        extra_kwargs = {
            'id': {'read_only': True},
        }
