from rest_framework import serializers
from .models import StarlinkTypeAbonnement

class StarlinkTypeAbonnementSerializer(serializers.ModelSerializer):
    class Meta:
        model = StarlinkTypeAbonnement
        fields = '__all__'

class InsertStarlinkTypeAbonnementSerializer(serializers.ModelSerializer):
    class Meta:
        model = StarlinkTypeAbonnement
        fields = ['description', 'prix_htva', 'tva', 'prix_ttc', 'prix_bif']