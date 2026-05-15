from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkDeclaration
from ..starlink_declaration_type.serialisers import J_StarlinkDeclarationTypeSerializer
from ..starlink_declaration_statut.serialisers import J_StarlinkDeclarationStatutSerializer
from ..starlink_client_kit_abonnement.serialisers import StarlinkClientKitAbonnementSerializer
from ..starlink_client.serialisers import J_StarlinkClientSerializer
from ..starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement
from gestionUtilisateur.modules.admin_user.models import admin_user_new
from datetime import date
import os
from django.conf import settings


def generate_code_declaration(declaration_type_id):
    """
    Génère un code unique : DECL-YYYYMMDD-{sequence 3 chiffres}
    Exemple : DECL-20260423-001, DECL-20260423-002
    """
    today = date.today().strftime('%Y%m%d')
    prefix = f"DECL-{today}-"
    count = StarlinkDeclaration.objects.filter(
        code_declaration__startswith=prefix
    ).count()
    return f"{prefix}{str(count + 1).zfill(3)}"


def save_declaration_file(uploaded_file, code_declaration):
    """Sauvegarde le fichier et retourne le chemin relatif"""
    ext = os.path.splitext(uploaded_file.name)[1]
    filename = f"{code_declaration}{ext}"
    relative_path = os.path.join('declarations', filename)
    absolute_path = os.path.join(settings.MEDIA_ROOT, relative_path)
    os.makedirs(os.path.dirname(absolute_path), exist_ok=True)
    with open(absolute_path, 'wb+') as f:
        for chunk in uploaded_file.chunks():
            f.write(chunk)
    return f"{settings.MEDIA_URL}{relative_path}"

class AdminUserSimpleSerializer(serializers.ModelSerializer):
    """Serializer complet pour afficher toutes les infos de l'utilisateur"""
    class Meta:
        model = admin_user_new
        fields = [
            'admin_id', 'nom', 'prenom', 'log_in', 'email_pro', 'telephone',
            'photo', 'profil_id', 'fonction_id', 'is_active', 'code_societe',
            'is_superuser', 'date_create', 'color', 'client_id','created_by'
        ]


class KitWithClientSerializer(serializers.ModelSerializer):
    """Serializer du kit avec les détails du client expandés"""
    client_id = J_StarlinkClientSerializer(read_only=True)

    class Meta:
        model = StarlinkClientKitAbonnement
        fields = '__all__'

class J_StarlinkDeclarationSerializer(FlexFieldsModelSerializer):
    """Serializer pour la lecture avec relations"""
    declaration_type_id = J_StarlinkDeclarationTypeSerializer(read_only=True)
    declaration_statut_id = J_StarlinkDeclarationStatutSerializer(read_only=True)
    user_id = AdminUserSimpleSerializer(read_only=True)
    kit_id = KitWithClientSerializer(read_only=True)
    nombre_reponses = serializers.SerializerMethodField()

    class Meta:
        model = StarlinkDeclaration
        fields = '__all__'
        expandable_fields = {
            'declaration_type_id': J_StarlinkDeclarationTypeSerializer,
            'declaration_statut_id': J_StarlinkDeclarationStatutSerializer,
            'user_id': AdminUserSimpleSerializer,
            'created_by': AdminUserSimpleSerializer,
            'kit_id': KitWithClientSerializer,
        }

    def get_nombre_reponses(self, obj):
        return obj.reponses.count()

class I_StarlinkDeclarationSerializer(serializers.ModelSerializer):
    """Serializer pour la création/modification"""
    # Champ virtuel pour recevoir le fichier uploadé (non stocké en DB)
    docu_file = serializers.FileField(write_only=True, required=False, allow_null=True)

    class Meta:
        model = StarlinkDeclaration
        fields = [
            'id', 'declaration_type_id', 'sujet', 'declaration_statut_id',
            'commentaire', 'user_id', 'date_creation', 'code_declaration',
            'docu_path', 'docu_file', 'kit_id','created_by'
        ]
        extra_kwargs = {
            'id': {'read_only': True},
            'date_creation': {'read_only': True},
            'code_declaration': {'read_only': True},  # généré automatiquement
            'docu_path': {'read_only': True},          # rempli automatiquement via docu_file
            'kit_id': {'required': False, 'allow_null': True},
        }

    def create(self, validated_data):
        uploaded_file = validated_data.pop('docu_file', None)
        type_id = validated_data.get('declaration_type_id')
        type_pk = type_id.pk if hasattr(type_id, 'pk') else type_id
        validated_data['code_declaration'] = generate_code_declaration(type_pk)
        if uploaded_file:
            validated_data['docu_path'] = save_declaration_file(
                uploaded_file, validated_data['code_declaration']
            )
        return super().create(validated_data)

    def update(self, instance, validated_data):
        uploaded_file = validated_data.pop('docu_file', None)
        if uploaded_file:
            code = instance.code_declaration or generate_code_declaration(
                instance.declaration_type_id.pk
            )
            validated_data['docu_path'] = save_declaration_file(uploaded_file, code)
        return super().update(instance, validated_data)
