from rest_framework import serializers
from .models import StarlinkMessagerie, StarlinkMessagerieCibles


class StarlinkMessagerieCiblesSerializer(serializers.ModelSerializer):
    class Meta:
        model = StarlinkMessagerieCibles
        fields = '__all__'


class StarlinkMessagerieSerializer(serializers.ModelSerializer):
    cibles = StarlinkMessagerieCiblesSerializer(many=True, read_only=True, source='starlinkmessageriecibles_set')
    
    class Meta:
        model = StarlinkMessagerie
        fields = '__all__'
        read_only_fields = ('date_envoi',)
        extra_kwargs = {
            'nature': {'help_text': 'Nature du message (champ libre)'}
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
    
    # Critères de filtrage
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
    auteur_id = serializers.IntegerField(
        required=True,
        help_text="ID de l'utilisateur auteur (requis)"
    )
    
    def validate_auteur_id(self, value):
        """Valide que l'utilisateur auteur existe"""
        from django.contrib.auth import get_user_model
        User = get_user_model()
        
        try:
            # Utiliser admin_id au lieu de id pour le modèle User personnalisé
            User.objects.get(admin_id=value)
            return value
        except User.DoesNotExist:
            raise serializers.ValidationError(f"Utilisateur avec l'ID {value} n'existe pas")
    
    def validate(self, data):
        """Validation - les critères de filtrage sont optionnels"""
        # Si aucun critère n'est fourni, le message sera envoyé à tous les clients
        # Pas de validation requise
        return data