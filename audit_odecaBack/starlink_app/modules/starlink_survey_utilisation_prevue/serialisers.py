from rest_framework import serializers

from starlink_app.modules.starlink_survey_type_utilisation.serialisers import starlink_survey_type_utilisationSerializer
from .models import starlink_survey_utilisation_prevue
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from starlink_app.modules.starlink_survey.serialisers import J_starlink_surveySerializer

class J_starlink_survey_utilisation_prevueSerializer(FlexFieldsModelSerializer):
    survey_id=serializers.PrimaryKeyRelatedField(read_only=True)
    utilisation_prevue_id=serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = starlink_survey_utilisation_prevue
        fields = '__all__'
        expandable_fields = {
            'survey_id': J_starlink_surveySerializer,
            'utilisation_prevue_id': starlink_survey_type_utilisationSerializer,
        }

class I_starlink_survey_utilisation_prevueSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = starlink_survey_utilisation_prevue
        fields = "__all__"