from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkDeclarationCategorie
from ..starlink_declaration_type.serialisers import J_StarlinkDeclarationTypeSerializer


class J_StarlinkDeclarationCategorieSerializer(FlexFieldsModelSerializer):
    """Serializer pour la lecture avec relations"""
    type_id = J_StarlinkDeclarationTypeSerializer(read_only=True)

    class Meta:
        model = StarlinkDeclarationCategorie
        fields = '__all__'
        expandable_fields = {
            'type_id': J_StarlinkDeclarationTypeSerializer,
        }


class I_StarlinkDeclarationCategorieSerializer(serializers.ModelSerializer):
    """Serializer pour la création/modification"""

    class Meta:
        model = StarlinkDeclarationCategorie
        fields = ['id', 'type_id', 'nom_categorie']
        extra_kwargs = {
            'id': {'read_only': True},
        }

    def validate_nom_categorie(self, value):
        if value and len(value.strip()) < 2:
            raise serializers.ValidationError(
                "Le nom de la catégorie doit contenir au moins 2 caractères."
            )
        return value.strip() if value else value
