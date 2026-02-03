from rest_framework import serializers
from .models import starlink_survey_json

class starlink_survey_jsonSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_survey_json
        fields = '__all__'

class Insertstarlink_survey_jsonSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_survey_json
        fields = "__all__"