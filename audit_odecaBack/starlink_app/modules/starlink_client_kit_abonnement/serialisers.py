from rest_framework import serializers
from .models import StarlinkClientKitAbonnement
from ..starlink_type_kit.serialisers import StarlinkTypeKitSerializer
from ..starlink_type_abonnement.serialisers import StarlinkTypeAbonnementSerializer

class StarlinkClientKitAbonnementSerializer(serializers.ModelSerializer):
    type_kit_details = StarlinkTypeKitSerializer(source='type_kit', read_only=True)
    type_abonnement_details = StarlinkTypeAbonnementSerializer(source='type_abonnement', read_only=True)
    
    class Meta:
        model = StarlinkClientKitAbonnement
        fields = '__all__'
        expandable_fields = {
            'type_kit': StarlinkTypeKitSerializer,
            'type_abonnement': StarlinkTypeAbonnementSerializer,
        }

class InsertStarlinkClientKitAbonnementSerializer(serializers.ModelSerializer):
    class Meta:
        model = StarlinkClientKitAbonnement
        fields = ['code_client', 'service_line', 'site', 'type_kit', 'type_abonnement']