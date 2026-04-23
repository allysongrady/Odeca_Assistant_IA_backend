from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkDeclaration
from ..starlink_declaration_type.serialisers import J_StarlinkDeclarationTypeSerializer
from ..starlink_declaration_statut.serialisers import J_StarlinkDeclarationStatutSerializer
from ..starlink_client_kit_abonnement.serialisers import StarlinkClientKitAbonnementSerializer
from gestionUtilisateur.modules.admin_user.models import admin_user_new
from datetime import date


def generate_code_declaration(declaration_type_id):
    """
    Génère un code unique : DECL-YYYYMMDD-{type_id}-{sequence}
    Exemple : DECL-20260414-1-3
    """
    today = date.today().strftime('%Y%m%d')
    prefix = f"DECL-{today}-{declaration_type_id}"
    # Compter les déclarations du même type créées aujourd'hui
    count = StarlinkDeclaration.objects.filter(
        code_declaration__startswith=prefix
    ).count()
    return f"{prefix}-{count + 1}"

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
    kit_id = StarlinkClientKitAbonnementSerializer(read_only=True)
    nombre_reponses = serializers.SerializerMethodField()

    class Meta:
        model = StarlinkDeclaration
        fields = '__all__'
        expandable_fields = {
            'declaration_type_id': J_StarlinkDeclarationTypeSerializer,
            'declaration_statut_id': J_StarlinkDeclarationStatutSerializer,
            'user_id': AdminUserSimpleSerializer,
            'kit_id': StarlinkClientKitAbonnementSerializer,
        }

    def get_nombre_reponses(self, obj):
        return obj.reponses.count()

class I_StarlinkDeclarationSerializer(serializers.ModelSerializer):
    """Serializer pour la création/modification"""
    class Meta:
        model = StarlinkDeclaration
        fields = [
            'id', 'declaration_type_id', 'sujet', 'declaration_statut_id',
            'commentaire', 'user_id', 'date_creation', 'code_declaration', 'docu_path', 'kit_id'
        ]
        extra_kwargs = {
            'id': {'read_only': True},
            'date_creation': {'read_only': True},
            'code_declaration': {'read_only': True},  # généré automatiquement
            'kit_id': {'required': False, 'allow_null': True},
        }

    def create(self, validated_data):
        type_id = validated_data.get('declaration_type_id')
        type_pk = type_id.pk if hasattr(type_id, 'pk') else type_id
        validated_data['code_declaration'] = generate_code_declaration(type_pk)
        return super().create(validated_data)
