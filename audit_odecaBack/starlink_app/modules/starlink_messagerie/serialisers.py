from rest_framework import serializers
from .models import StarlinkMessagerie, StarlinkMessagerieCibles
from rest_flex_fields import FlexFieldsModelSerializer


class StarlinkMessagerieCiblesSerializer(FlexFieldsModelSerializer):
    # Champ dynamique pour permettre l'expand de cible_id
    cible_id = serializers.SerializerMethodField()
    
    class Meta:
        model = StarlinkMessagerieCibles
        fields = '__all__'
        expandable_fields = {
            'message': 'starlink_app.modules.starlink_messagerie.serialisers.StarlinkMessagerieSerializer',
            'cible_id': 'starlink_app.modules.starlink_client.serialisers.J_StarlinkClientSerializer',
        }
    
    def get_cible_id(self, obj):
        """
        Retourne l'ID ou les détails de la cible selon si c'est expandé
        """
        # Si pas d'expand, retourner juste l'ID
        request = self.context.get('request')
        if not request or 'cible_id' not in request.query_params.get('expand', ''):
            return obj.cible_id
        
        # Si expand demandé, retourner les détails selon le type
        if obj.type_cible == 'client' and obj.cible_id:
            try:
                from ..starlink_client.models import StarlinkClient
                from ..starlink_client.serialisers import J_StarlinkClientSerializer
                client = StarlinkClient.objects.get(id=obj.cible_id)
                return J_StarlinkClientSerializer(client, context=self.context).data
            except StarlinkClient.DoesNotExist:
                return obj.cible_id
        
        return obj.cible_id


class StarlinkMessagerieSerializer(FlexFieldsModelSerializer):
    cibles = StarlinkMessagerieCiblesSerializer(many=True, read_only=True, source='starlinkmessageriecibles_set')
    
    class Meta:
        model = StarlinkMessagerie
        fields = '__all__'
        read_only_fields = ('date_envoi',)
        extra_kwargs = {
            'nature': {'help_text': 'Nature du message (champ libre)'}
        }
        expandable_fields = {
            'auteur': 'gestionUtilisateur.modules.admin_user.serialisers.I_AdminUserSerializer2',
            'nature_client': 'starlink_app.modules.starlink_client_nature.serialisers.StarlinkClientNatureSerializer',
            'cibles': (StarlinkMessagerieCiblesSerializer, {'source': 'starlinkmessageriecibles_set', 'many': True}),
        }


class EnvoiMessagerieSerializer(serializers.Serializer):
    """Serializer pour l'envoi de messages avec critères de filtrage"""
    objet = serializers.CharField(max_length=255)
    contenu = serializers.CharField()
    nature = serializers.CharField(
        max_length=50,
        required=False,
        allow_blank=True,
        help_text="Nature du message (champ libre)"
    )
    priorite = serializers.ChoiceField(
        choices=StarlinkMessagerie.PRIORITE_CHOICES,
        default='normale'
    )
    template_path = serializers.CharField(max_length=255, required=False, allow_blank=True)
    document = serializers.FileField(required=False, allow_null=True, help_text="Fichier joint au message (optionnel)")
    
    # Critères de filtrage - acceptent string ou liste
    kits_cibles = serializers.CharField(
        required=False,
        allow_blank=True,
        help_text="Liste des IDs de type_client (array ou string)"
    )
    abonnements_cibles = serializers.CharField(
        required=False,
        allow_blank=True,
        help_text="Liste des IDs de type_abonnement (array ou string)"
    )
    nature_client_cibles = serializers.CharField(
        required=False,
        allow_blank=True,
        help_text="Liste des IDs de nature_client (array ou string)"
    )
    
    # Champ requis pour spécifier l'auteur
    auteur_id = serializers.CharField(
        required=True,
        help_text="ID de l'utilisateur auteur (requis)"
    )
    
    def validate_auteur_id(self, value):
        """Valide que l'utilisateur auteur existe"""
        from django.contrib.auth import get_user_model
        User = get_user_model()
        
        try:
            # Convertir en entier
            auteur_id = int(value)
            # Utiliser admin_id au lieu de id pour le modèle User personnalisé
            User.objects.get(admin_id=auteur_id)
            return auteur_id
        except (ValueError, TypeError):
            raise serializers.ValidationError("L'ID auteur doit être un nombre entier")
        except User.DoesNotExist:
            raise serializers.ValidationError(f"Utilisateur avec l'ID {value} n'existe pas")
    
    def validate_kits_cibles(self, value):
        """Convertit string en liste d'entiers"""
        return self._parse_list_field(value, "kits_cibles")
    
    def validate_abonnements_cibles(self, value):
        """Convertit string en liste d'entiers"""
        return self._parse_list_field(value, "abonnements_cibles")
    
    def validate_nature_client_cibles(self, value):
        """Convertit string en liste d'entiers"""
        return self._parse_list_field(value, "nature_client_cibles")
    
    def _parse_list_field(self, value, field_name):
        """Parse une liste depuis string ou array"""
        if not value:
            return []
        
        # Si c'est déjà une liste
        if isinstance(value, list):
            try:
                return [int(x) for x in value]
            except (ValueError, TypeError):
                raise serializers.ValidationError(f"Tous les éléments de {field_name} doivent être des entiers")
        
        # Si c'est une string, essayer de parser
        if isinstance(value, str):
            try:
                # Supprimer les crochets et espaces
                clean_value = value.strip('[]').replace(' ', '')
                if not clean_value:
                    return []
                # Séparer par virgule et convertir en entiers
                return [int(x.strip()) for x in clean_value.split(',') if x.strip()]
            except (ValueError, TypeError):
                raise serializers.ValidationError(f"Format invalide pour {field_name}. Utilisez [1,2,3] ou '1,2,3'")
        
        raise serializers.ValidationError(f"Format invalide pour {field_name}")
    
    def validate(self, data):
        """Validation - les critères de filtrage sont optionnels"""
        # Si aucun critère n'est fourni, le message sera envoyé à tous les clients
        # Pas de validation requise
        return data