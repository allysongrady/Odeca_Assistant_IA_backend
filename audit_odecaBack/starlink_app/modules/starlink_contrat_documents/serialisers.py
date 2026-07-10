from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import starlink_contrat_documents
from ..starlink_type_document.serialisers import J_StarlinkTypeDocumentSerializer
from ..starlink_contrat.serialisers import J_starlink_contratSerializer


class J_starlink_contrat_documentsSerializer(FlexFieldsModelSerializer):
    """Serializer pour la lecture avec relations"""
    type_document_id = serializers.PrimaryKeyRelatedField(read_only=True)
    contrat_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = starlink_contrat_documents
        fields = '__all__'
        expandable_fields = {
            'type_document_id': J_StarlinkTypeDocumentSerializer,
            'contrat_id': J_starlink_contratSerializer,
        }


class I_starlink_contrat_documentsSerializer(serializers.ModelSerializer):
    """Serializer pour la création/modification"""

    class Meta:
        model = starlink_contrat_documents
        fields = ['id', 'type_document_id', 'contrat_id', 'document_path']
        extra_kwargs = {
            'id': {'read_only': True},
        }

   
