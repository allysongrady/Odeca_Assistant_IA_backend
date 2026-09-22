from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkDeclarationReponse
from ..starlink_declaration.serialisers import J_StarlinkDeclarationSerializer, AdminUserSimpleSerializer
from ..starlink_declaration_statut.serialisers import J_StarlinkDeclarationStatutSerializer
import os
from django.conf import settings


def save_reponse_file(uploaded_file, reponse_id):
    """Sauvegarde le fichier et retourne le chemin relatif attendu par FileField."""
    ext = os.path.splitext(uploaded_file.name)[1]
    filename = f"REP-{reponse_id}{ext}"
    relative_path = os.path.normpath(os.path.join('declarations', 'reponses', filename)).replace('\\', '/')
    absolute_path = os.path.join(settings.MEDIA_ROOT, relative_path)
    os.makedirs(os.path.dirname(absolute_path), exist_ok=True)
    with open(absolute_path, 'wb+') as f:
        for chunk in uploaded_file.chunks():
            f.write(chunk)
    return relative_path


class J_StarlinkDeclarationReponseSerializer(FlexFieldsModelSerializer):
    """Serializer pour la lecture avec relations"""
    declaration_id = J_StarlinkDeclarationSerializer(read_only=True)
    declaration_statut_id = J_StarlinkDeclarationStatutSerializer(read_only=True)
    user_id = AdminUserSimpleSerializer(read_only=True)

    class Meta:
        model = StarlinkDeclarationReponse
        fields = '__all__'
        expandable_fields = {
            'declaration_id': J_StarlinkDeclarationSerializer,
            'declaration_statut_id': J_StarlinkDeclarationStatutSerializer,
            'user_id': AdminUserSimpleSerializer
        }


class I_StarlinkDeclarationReponseSerializer(serializers.ModelSerializer):
    """Serializer pour la création/modification"""
    docu_file = serializers.FileField(write_only=True, required=False, allow_null=True)

    class Meta:
        model = StarlinkDeclarationReponse
        fields = [
            'id', 'declaration_id', 'declaration_statut_id', 'reponse',
            'user_id', 'date_reponse', 'client_id', 'docu_path', 'docu_file', 'statut'
        ]
        extra_kwargs = {
            'id': {'read_only': True},
            'date_reponse': {'read_only': True},
            'docu_path': {'read_only': True},
            'statut': {'required': False},
        }

    def create(self, validated_data):
        uploaded_file = validated_data.pop('docu_file', None)
        instance = super().create(validated_data)
        if uploaded_file:
            instance.docu_path = save_reponse_file(uploaded_file, instance.id)
            instance.save(update_fields=['docu_path'])
        return instance

    def update(self, instance, validated_data):
        uploaded_file = validated_data.pop('docu_file', None)
        instance = super().update(instance, validated_data)
        if uploaded_file:
            instance.docu_path = save_reponse_file(uploaded_file, instance.id)
            instance.save(update_fields=['docu_path'])
        return instance
