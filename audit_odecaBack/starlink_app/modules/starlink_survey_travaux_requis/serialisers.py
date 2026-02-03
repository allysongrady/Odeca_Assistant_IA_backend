from rest_framework import serializers
from .models import starlink_survey_travaux_requis

class starlink_survey_travaux_requisSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_survey_travaux_requis
        fields = '__all__'

class Insertstarlink_survey_travaux_requisSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_survey_travaux_requis
        fields = "__all__"