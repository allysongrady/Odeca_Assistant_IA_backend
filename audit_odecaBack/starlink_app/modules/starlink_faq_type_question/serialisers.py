from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkFaqTypeQuestion


class J_StarlinkFaqTypeQuestionSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = StarlinkFaqTypeQuestion
        fields = '__all__'


class I_StarlinkFaqTypeQuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = StarlinkFaqTypeQuestion
        fields = '__all__'
        extra_kwargs = {'id': {'read_only': True}}

    def validate_description(self, value):
        if not value or len(value.strip()) < 2:
            raise serializers.ValidationError("La description doit contenir au moins 2 caractères.")
        return value.strip()
