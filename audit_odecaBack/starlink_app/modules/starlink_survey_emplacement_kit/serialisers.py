from rest_framework import serializers
from .models import starlink_survey_emplacement_kit

class starlink_survey_emplacement_kitSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_survey_emplacement_kit
        fields = '__all__'

class Insertstarlink_survey_emplacement_kitSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_survey_emplacement_kit
        fields = "__all__"