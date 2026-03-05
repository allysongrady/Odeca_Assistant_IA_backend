from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkDeclaration
from ..starlink_declaration_type.serialisers import J_StarlinkDeclarationTypeSerializer
from ..starlink_declaration_statut.serialisers import J_StarlinkDeclarationStatutSerializer
from gestionUtilisateur.modules.admin_user.models import admin_user_new

class AdminUserSimpleSerializer(serializers.ModelSerializer):
    """Serializer complet pour afficher toutes les infos de l'utilisateur"""
    class Meta:
        model = admin_user_new
        fields = [
            'admin_id', 'nom', 'prenom', 'log_in', 'email_pro', 'telephone',
            'photo', 'profil_id', 'fonction_id', 'is_active', 'code_societe',
            'is_superuser', 'date_create', 'color', 'client_id'
        ]

class J_StarlinkDeclarationSerializer(FlexFieldsModelSerializer):
    """Serializer pour la lecture avec relations"""
    declaration_type_id = J_StarlinkDeclarationTypeSerializer(read_only=True)
    declaration_statut_id = J_StarlinkDeclarationStatutSerializer(read_only=True)
    user_id = AdminUserSimpleSerializer(read_only=True)
    nombre_reponses = serializers.SerializerMethodField()
    
    class Meta:
        model = StarlinkDeclaration
        fields = '__all__'
        expandable_fields = {
            'declaration_type_id': J_StarlinkDeclarationTypeSerializer,
            'declaration_statut_id': J_StarlinkDeclarationStatutSerializer,
            'user_id': AdminUserSimpleSerializer
        }
    
    def get_nombre_reponses(self, obj):
        return obj.reponses.count()

class I_StarlinkDeclarationSerializer(serializers.ModelSerializer):
    """Serializer pour la création/modification"""
    class Meta:
        model = StarlinkDeclaration
        fields = ['id', 'declaration_type_id', 'sujet', 'declaration_statut_id', 'commentaire', 'user_id', 'date_creation']
        extra_kwargs = {
            'id': {'read_only': True},
            'date_creation': {'read_only': True},
        }
