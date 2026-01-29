from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkClient
from ..starlink_type_client.serialisers import J_StarlinkTypeClientSerializer
from ..starlink_client_nature.serialisers import StarlinkClientNatureSerializer

class J_StarlinkClientSerializer(FlexFieldsModelSerializer):
    """
    Serializer pour la lecture des clients Starlink (avec relations)
    """
    type_client = J_StarlinkTypeClientSerializer(read_only=True)
    nature_client_id = StarlinkClientNatureSerializer(read_only=True)
    
    class Meta:
        model = StarlinkClient
        fields = '__all__'
        expandable_fields = {
            'type_client': J_StarlinkTypeClientSerializer,
            'nature_client_id': StarlinkClientNatureSerializer
        }

class I_StarlinkClientSerializer(serializers.ModelSerializer):
    """
    Serializer pour la création/modification des clients Starlink
    """
    
    class Meta:
        model = StarlinkClient
        fields = '__all__'
        extra_kwargs = {
            'id': {'read_only': True},
            'code_new': {'read_only': True},  # Généré automatiquement par PostgreSQL
        }
    
    def validate_email(self, value):
        """
        Valider le format de l'email
        """
        if value and not value.strip():
            return None
        return value
    
    def validate_telephone(self, value):
        """
        Valider le format du téléphone
        """
        if value and not value.strip():
            return None
        return value
    
    def validate_nom(self, value):
        """
        Valider que le nom n'est pas vide
        """
        if value and not value.strip():
            raise serializers.ValidationError("Le nom ne peut pas être vide")
        return value.strip() if value else value

class StarlinkClientReadSerializer(FlexFieldsModelSerializer):
    """
    Serializer optimisé pour la lecture seule (inclut code_new)
    """
    type_client = J_StarlinkTypeClientSerializer(read_only=True)
    nature_client_id = StarlinkClientNatureSerializer(read_only=True)
    
    class Meta:
        model = StarlinkClient
        fields = [
            'id', 'nom', 'type_client', 'telephone', 'email', 
            'code', 'personne_contact', 'nature_client_id', 
            'nif', 'code_new'  # Inclus dans les réponses GET
        ]
        read_only_fields = ['id', 'code_new']