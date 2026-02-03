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
    
    def validate(self, data):
        """Validation pour s'assurer qu'au moins un critère est fourni"""
        kits_cibles = data.get('kits_cibles', [])
        abonnements_cibles = data.get('abonnements_cibles', [])
        
        if not kits_cibles and not abonnements_cibles:
            raise serializers.ValidationError(
                "Au moins un critère de filtrage doit être fourni (kits_cibles ou abonnements_cibles)"
            )
        
        return data