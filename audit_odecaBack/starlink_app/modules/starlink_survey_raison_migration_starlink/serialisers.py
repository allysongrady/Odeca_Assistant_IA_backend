from rest_framework import serializers
from .models import starlink_survey_raison_migration_starlink

class starlink_survey_raison_migration_starlinkSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_survey_raison_migration_starlink
        fields = '__all__'

class Insertstarlink_survey_raison_migration_starlinkSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_survey_raison_migration_starlink
        fields = "__all__"