from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import starlink_contrat_kits
from ..starlink_type_document.serialisers import J_StarlinkTypeDocumentSerializer
from ..starlink_contrat.serialisers import J_starlink_contratSerializer


class J_starlink_contrat_kitsSerializer(FlexFieldsModelSerializer):
    """Serializer pour la lecture avec relations"""
    contrat_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = starlink_contrat_kits
        fields = '__all__'
        expandable_fields = {
            'contrat_id': J_starlink_contratSerializer,
        }


class I_starlink_contrat_kitsSerializer(serializers.ModelSerializer):
    """Serializer pour la création/modification"""

    class Meta:
        model = starlink_contrat_kits
        fields = ['id', 'kit_id', 'abonnement_id', 'contrat_id', 'nbre']
        extra_kwargs = {
            'id': {'read_only': True},
        }

   
