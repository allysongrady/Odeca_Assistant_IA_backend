from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkFaqInfos
from ..starlink_faq_type_question.serialisers import J_StarlinkFaqTypeQuestionSerializer


class J_StarlinkFaqInfosSerializer(FlexFieldsModelSerializer):
    type_question_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = StarlinkFaqInfos
        fields = '__all__'
        expandable_fields = {
            'type_question_id': J_StarlinkFaqTypeQuestionSerializer,
        }


class I_StarlinkFaqInfosSerializer(serializers.ModelSerializer):
    class Meta:
        model = StarlinkFaqInfos
        fields = '__all__'
        extra_kwargs = {'id': {'read_only': True}}
