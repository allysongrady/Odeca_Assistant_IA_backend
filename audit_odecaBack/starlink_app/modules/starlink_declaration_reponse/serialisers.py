from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkDeclarationReponse
from ..starlink_declaration.serialisers import J_StarlinkDeclarationSerializer
from ..starlink_declaration_statut.serialisers import J_StarlinkDeclarationStatutSerializer

class J_StarlinkDeclarationReponseSerializer(FlexFieldsModelSerializer):
    """Serializer pour la lecture avec relations"""
    declaration_id = J_StarlinkDeclarationSerializer(read_only=True)
    declaration_statut_id = J_StarlinkDeclarationStatutSerializer(read_only=True)
    
    class Meta:
        model = StarlinkDeclarationReponse
        fields = '__all__'
        expandable_fields = {
            'declaration_id': J_StarlinkDeclarationSerializer,
            'declaration_statut_id': J_StarlinkDeclarationStatutSerializer
        }

class I_StarlinkDeclarationReponseSerializer(serializers.ModelSerializer):
    """Serializer pour la création/modification"""
    class Meta:
        model = StarlinkDeclarationReponse
        fields = ['id', 'declaration_id', 'declaration_statut_id', 'reponse', 'date_reponse']
        extra_kwargs = {
            'id': {'read_only': True},
            'date_reponse': {'read_only': True},
        }
