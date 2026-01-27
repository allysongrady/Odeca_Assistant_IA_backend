from rest_framework import serializers
from .models import StarlinkTypeKit

class StarlinkTypeKitSerializer(serializers.ModelSerializer):
    class Meta:
        model = StarlinkTypeKit
        fields = '__all__'

class InsertStarlinkTypeKitSerializer(serializers.ModelSerializer):
    class Meta:
        model = StarlinkTypeKit
        fields = ['description', 'nom', 'image', 'htva', 'tva', 'ttc', 'prix']