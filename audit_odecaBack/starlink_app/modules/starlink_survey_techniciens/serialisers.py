from rest_framework import serializers
from .models import starlink_survey_techniciens
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from starlink_app.modules.starlink_survey.serialisers import J_starlink_surveySerializer

class J_starlink_survey_techniciensSerializer(FlexFieldsModelSerializer):
    survey_id=serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = starlink_survey_techniciens
        fields = '__all__'
        expandable_fields = {
            'survey_id': J_starlink_surveySerializer,
            
        }

class I_starlink_survey_techniciensSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = starlink_survey_techniciens
        fields = "__all__"