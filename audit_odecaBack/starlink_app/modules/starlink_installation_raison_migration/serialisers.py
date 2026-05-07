from rest_framework import serializers
from .models import starlink_installation_raison_migration

class I_StarlinkInstallationRaisonMigrationSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_installation_raison_migration
        fields = '__all__'