from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkDeclarationSites
from ..starlink_declaration.serialisers import J_StarlinkDeclarationSerializer

class J_StarlinkDeclarationSitesSerializer(FlexFieldsModelSerializer):
    declaration_id = J_StarlinkDeclarationSerializer(read_only=True)

    class Meta:
        model = StarlinkDeclarationSites
        fields = '__all__'
        expandable_fields = {
            'declaration_id': J_StarlinkDeclarationSerializer,
        }

class I_StarlinkDeclarationSitesSerializer(serializers.ModelSerializer):
    class Meta:
        model = StarlinkDeclarationSites
        fields = '__all__'
        extra_kwargs = {
            'id': {'read_only': True},
        }
