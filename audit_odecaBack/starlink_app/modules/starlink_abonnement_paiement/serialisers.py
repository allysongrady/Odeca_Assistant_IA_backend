from rest_framework import serializers
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from django.conf import settings
from .models import StarlinkAbonnementPaiement
from ..starlink_client.serialisers import J_StarlinkClientSerializer
from gestionUtilisateur.modules.admin_user.serialisers import I_AdminUserSerializer2

class StarlinkAbonnementPaiementSerializer(FlexFieldsModelSerializer):
    
    class Meta:
        model = StarlinkAbonnementPaiement
        fields = '__all__'
        expandable_fields = {
            'client': J_StarlinkClientSerializer,
            'user': I_AdminUserSerializer2,
        }

class InsertStarlinkAbonnementPaiementSerializer(serializers.ModelSerializer):
    path = serializers.CharField(required=False, allow_blank=True, help_text="Chemin du document uploadé")
    
    class Meta:
        model = StarlinkAbonnementPaiement
        fields = [
            'client', 'code_client', 'date_debut', 'date_fin', 
            'montant', 'path', 'user'
        ]
        
    def create(self, validated_data):
        # Auto-assign user from request if not provided
        if 'user' not in validated_data and self.context.get('request'):
            validated_data['user'] = self.context['request'].user
        return super().create(validated_data)

class UpdateStarlinkAbonnementPaiementSerializer(serializers.ModelSerializer):
    path = serializers.CharField(required=False, allow_blank=True, help_text="Chemin du document uploadé")
    
    class Meta:
        model = StarlinkAbonnementPaiement
        fields = [
            'client', 'code_client', 'date_debut', 'date_fin', 
            'montant', 'path'
        ]