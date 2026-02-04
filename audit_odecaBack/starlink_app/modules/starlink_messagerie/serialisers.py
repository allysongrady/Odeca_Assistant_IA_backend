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
    kits_cibles = serializers.ListField(
        child=serializers.IntegerField(),
        required=False,
        allow_empty=True,
        help_text="Liste des IDs de type_client"
    )
    abonnements_cibles = serializers.ListField(
        child=serializers.IntegerField(),
        required=False,
        allow_empty=True,
        help_text="Liste des IDs de type_abonnement"
    )
    nature_client_cibles = serializers.ListField(
        child=serializers.IntegerField(),
        required=False,
        allow_empty=True,
        help_text="Liste des IDs de nature_client"
    )
    
    # Champ requis pour spécifier l'auteur
    auteur_id = serializers.CharField(
        required=True,
        help_text="ID de l'utilisateur auteur (requis)"
    )
    
    def to_internal_value(self, data):
        """
        Convertit les données d'entrée, en gérant les arrays envoyés comme form-data
        """
        # Créer une copie mutable des données
        if hasattr(data, '_mutable'):
            data._mutable = True
        
        # Convertir les champs array s'ils sont des strings
        array_fields = ['kits_cibles', 'abonnements_cibles', 'nature_client_cibles']
        
        for field_name in array_fields:
            if field_name in data:
                field_value = data.get(field_name)
                
                # Si c'est une liste, la garder telle quelle
                if isinstance(field_value, list):
                    continue
                    
                # Si c'est une string, essayer de la parser
                if isinstance(field_value, str):
                    try:
                        # Essayer de parser comme JSON
                        import json
                        parsed_value = json.loads(field_value)
                        if isinstance(parsed_value, list):
                            data[field_name] = parsed_value
                            continue
                    except (json.JSONDecodeError, ValueError):
                        pass
                    
                    # Si ce n'est pas du JSON, essayer de splitter par virgule
                    try:
                        if ',' in field_value:
                            data[field_name] = [int(x.strip()) for x in field_value.split(',') if x.strip().isdigit()]
                        elif field_value.strip().isdigit():
                            data[field_name] = [int(field_value.strip())]
                        else:
                            data[field_name] = []
                    except (ValueError, AttributeError):
                        data[field_name] = []
                
                # Si c'est un QueryDict avec plusieurs valeurs
                elif hasattr(data, 'getlist'):
                    list_values = data.getlist(field_name)
                    try:
                        data[field_name] = [int(x) for x in list_values if str(x).isdigit()]
                    except (ValueError, TypeError):
                        data[field_name] = []
        
        return super().to_internal_value(data)
    
    def validate_auteur_id(self, value):
        """Valide que l'utilisateur auteur existe"""
        from django.contrib.auth import get_user_model
        User = get_user_model()
        
        try:
            # Convertir en entier si c'est une string
            if isinstance(value, str):
                auteur_id = int(value)
            else:
                auteur_id = value
                
            # Utiliser admin_id au lieu de id pour le modèle User personnalisé
            User.objects.get(admin_id=auteur_id)
            return auteur_id
        except (ValueError, TypeError):
            raise serializers.ValidationError("L'ID auteur doit être un nombre entier")
        except User.DoesNotExist:
            raise serializers.ValidationError(f"Utilisateur avec l'ID {value} n'existe pas")
    
    def validate(self, data):
        """Validation - les critères de filtrage sont optionnels"""
        # Si aucun critère n'est fourni, le message sera envoyé à tous les clients
        # Pas de validation requise
        return data