from rest_framework import serializers
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from .models import StarlinkClientNature


class StarlinkClientNatureSerializer(FlexFieldsModelSerializer):
    """
    Serializer pour la lecture des natures de clients Starlink
    """
    
    class Meta:
        model = StarlinkClientNature
        fields = '__all__'
        read_only_fields = ('id',)


class InsertStarlinkClientNatureSerializer(serializers.ModelSerializer):
    """
    Serializer pour la création/modification des natures de clients Starlink
    """
    
    class Meta:
        model = StarlinkClientNature
        fields = '__all__'
        extra_kwargs = {
            'id': {'read_only': True},
            'description': {'required': True}
        }
    
    def validate_description(self, value):
        """
        Valider que la description n'est pas vide
        """
        if not value or not value.strip():
            raise serializers.ValidationError("La description ne peut pas être vide")
        return value.strip()
    
    def validate(self, attrs):
        """
        Validation globale
        """
        # Vérifier l'unicité de la description (case insensitive)
        description = attrs.get('description', '').strip()
        if description:
            existing = StarlinkClientNature.objects.filter(
                description__iexact=description
            )
            # Exclure l'instance actuelle lors de la mise à jour
            if self.instance:
                existing = existing.exclude(pk=self.instance.pk)
            
            if existing.exists():
                raise serializers.ValidationError({
                    'description': 'Une nature avec cette description existe déjà'
                })
        
        return attrs