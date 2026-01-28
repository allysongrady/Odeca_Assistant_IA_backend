from rest_framework import serializers
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from django.conf import settings
from .models import StarlinkAbonnementPaiement
from ..starlink_client.serialisers import J_StarlinkClientSerializer
from ..starlink_client_kit_abonnement.serialisers import StarlinkClientKitAbonnementSerializer
from gestionUtilisateur.modules.admin_user.serialisers import I_AdminUserSerializer2


class StarlinkAbonnementPaiementSerializer(FlexFieldsModelSerializer):
    
    class Meta:
        model = StarlinkAbonnementPaiement
        fields = [
            'id', 'date_insertion', 'client', 'code_client', 
            'montant', 'path', 'commentaire', 'user', 
            'client_kit_abonnement', 'echeance_id'
        ]
        expandable_fields = {
            'client': J_StarlinkClientSerializer,
            'client_kit_abonnement': StarlinkClientKitAbonnementSerializer,
            'user': I_AdminUserSerializer2,
        }


class InsertStarlinkAbonnementPaiementSerializer(serializers.ModelSerializer):
    document = serializers.FileField(required=False, write_only=True, help_text="Document de paiement à uploader")
    
    class Meta:
        model = StarlinkAbonnementPaiement
        fields = [
            'client', 'code_client', 'montant', 'path', 'commentaire', 
            'user', 'client_kit_abonnement', 'echeance_id', 'document'
        ]
        
    def create(self, validated_data):
        # Gérer l'upload du document
        document = validated_data.pop('document', None)
        
        # Auto-assign user from request if not provided
        if 'user' not in validated_data and self.context.get('request'):
            validated_data['user'] = self.context['request'].user
            
        instance = super().create(validated_data)
        
        # Si un document est fourni, le sauvegarder et mettre à jour le path
        if document:
            from django.core.files.storage import default_storage
            import os
            
            # Créer un nom de fichier unique
            file_name = f"paiement_{instance.id}_{document.name}"
            file_path = f"paiements/{file_name}"
            
            # Sauvegarder le fichier
            saved_path = default_storage.save(file_path, document)
            
            # S'assurer que le path commence par "media/paiements/"
            if not saved_path.startswith('media/'):
                saved_path = f"media/{saved_path}"
            
            # Mettre à jour le path dans l'instance
            instance.path = saved_path
            instance.save()
            
        return instance


class UpdateStarlinkAbonnementPaiementSerializer(serializers.ModelSerializer):
    document = serializers.FileField(required=False, write_only=True, help_text="Document de paiement à uploader")
    
    class Meta:
        model = StarlinkAbonnementPaiement
        fields = [
            'client', 'code_client', 'montant', 'path', 'commentaire', 
            'client_kit_abonnement', 'echeance_id', 'document'
        ]
        
    def update(self, instance, validated_data):
        # Gérer l'upload du document
        document = validated_data.pop('document', None)
        
        # Mettre à jour les autres champs
        instance = super().update(instance, validated_data)
        
        # Si un nouveau document est fourni
        if document:
            from django.core.files.storage import default_storage
            import os
            
            # Supprimer l'ancien fichier s'il existe
            if instance.path and default_storage.exists(instance.path):
                default_storage.delete(instance.path)
            
            # Créer un nom de fichier unique
            file_name = f"paiement_{instance.id}_{document.name}"
            file_path = f"paiements/{file_name}"
            
            # Sauvegarder le nouveau fichier
            saved_path = default_storage.save(file_path, document)
            
            # S'assurer que le path commence par "media/paiements/"
            if not saved_path.startswith('media/'):
                saved_path = f"media/{saved_path}"
            
            # Mettre à jour le path
            instance.path = saved_path
            instance.save()
            
        return instance