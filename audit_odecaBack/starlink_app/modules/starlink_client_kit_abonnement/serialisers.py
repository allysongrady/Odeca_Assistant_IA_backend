from rest_framework import serializers
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from .models import StarlinkClientKitAbonnement
from ..starlink_type_kit.serialisers import StarlinkTypeKitSerializer
from ..starlink_type_abonnement.serialisers import StarlinkTypeAbonnementSerializer
from ..starlink_client.serialisers import J_StarlinkClientSerializer

class StarlinkClientKitAbonnementSerializer(FlexFieldsModelSerializer):
    
    class Meta:
        model = StarlinkClientKitAbonnement
        fields = '__all__'
        expandable_fields = {
            'type_kit': StarlinkTypeKitSerializer,
            'type_abonnement': StarlinkTypeAbonnementSerializer,
            'client_id': J_StarlinkClientSerializer,
        }

class InsertStarlinkClientKitAbonnementSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = StarlinkClientKitAbonnement
        fields = ['code_client', 'service_line', 'site', 'type_kit', 'type_abonnement', 'client_id']