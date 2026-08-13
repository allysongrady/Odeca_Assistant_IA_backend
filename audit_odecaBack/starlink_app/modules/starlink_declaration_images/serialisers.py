from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkDeclarationImages
from ..starlink_declaration.serialisers import J_StarlinkDeclarationSerializer

class J_StarlinkDeclarationImagesSerializer(FlexFieldsModelSerializer):
    declaration_id = serializers.PrimaryKeyRelatedField(read_only=True)
    

    class Meta:
        model = StarlinkDeclarationImages
        fields = '__all__'
        expandable_fields = {
            'declaration_id': J_StarlinkDeclarationSerializer,
        }

class I_StarlinkDeclarationImagesSerializer(serializers.ModelSerializer):
    class Meta:
        model = StarlinkDeclarationImages
        fields = '__all__'
        extra_kwargs = {
            'id': {'read_only': True},
        }
