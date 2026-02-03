from rest_framework import serializers
from .models import starlink_survey_obstacle_trouve

class starlink_survey_obstacle_trouveSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_survey_obstacle_trouve
        fields = '__all__'

class Insertstarlink_survey_obstacle_trouveSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_survey_obstacle_trouve
        fields = "__all__"