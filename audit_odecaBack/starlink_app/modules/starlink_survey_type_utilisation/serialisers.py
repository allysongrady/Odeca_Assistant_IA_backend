from rest_framework import serializers
from .models import starlink_survey_type_utilisation

class starlink_survey_type_utilisationSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_survey_type_utilisation
        fields = '__all__'

class Insertstarlink_survey_type_utilisationSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_survey_type_utilisation
        fields = "__all__"