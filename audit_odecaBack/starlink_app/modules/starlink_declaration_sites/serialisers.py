from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer

from starlink_app.modules.starlink_client_kit_abonnement.serialisers import StarlinkClientKitAbonnementSerializer
from .models import StarlinkDeclarationSites
from ..starlink_declaration.serialisers import J_StarlinkDeclarationSerializer

class J_StarlinkDeclarationSitesSerializer(FlexFieldsModelSerializer):
    site_id = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model = StarlinkDeclarationSites
        fields = '__all__'
        expandable_fields = {
            'site_id': StarlinkClientKitAbonnementSerializer,
        }

class I_StarlinkDeclarationSitesSerializer(serializers.ModelSerializer):
    class Meta:
        model = StarlinkDeclarationSites
        fields = '__all__'
        extra_kwargs = {
            'id': {'read_only': True},
        }
