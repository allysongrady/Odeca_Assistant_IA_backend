from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkDeclaration
from ..starlink_declaration_type.serialisers import J_StarlinkDeclarationTypeSerializer
from ..starlink_declaration_statut.serialisers import J_StarlinkDeclarationStatutSerializer

class J_StarlinkDeclarationSerializer(FlexFieldsModelSerializer):
    """Serializer pour la lecture avec relations"""
    declaration_type_id = J_StarlinkDeclarationTypeSerializer(read_only=True)
    declaration_statut_id = J_StarlinkDeclarationStatutSerializer(read_only=True)
    
    class Meta:
        model = StarlinkDeclaration
        fields = '__all__'
        expandable_fields = {
            'declaration_type_id': J_StarlinkDeclarationTypeSerializer,
            'declaration_statut_id': J_StarlinkDeclarationStatutSerializer
        }

class I_StarlinkDeclarationSerializer(serializers.ModelSerializer):
    """Serializer pour la création/modification"""
    class Meta:
        model = StarlinkDeclaration
        fields = ['id', 'declaration_type_id', 'sujet', 'declaration_statut_id', 'commentaire', 'date_creation']
        extra_kwargs = {
            'id': {'read_only': True},
            'date_creation': {'read_only': True},
        }
