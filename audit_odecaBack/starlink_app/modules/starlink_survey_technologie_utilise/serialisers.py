from rest_framework import serializers
from .models import starlink_survey_technologie_utilise

class starlink_survey_technologie_utiliseSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_survey_technologie_utilise
        fields = '__all__'

class Insertstarlink_survey_technologie_utiliseSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_survey_technologie_utilise
        fields = "__all__"