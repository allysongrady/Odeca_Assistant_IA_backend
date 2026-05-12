from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkFaqInfos
from ..starlink_faq_type_question.serialisers import J_StarlinkFaqTypeQuestionSerializer


class J_StarlinkFaqInfosSerializer(FlexFieldsModelSerializer):
    type_question_id = serializers.PrimaryKeyRelatedField(read_only=True)
    path_image_url = serializers.SerializerMethodField()
    path_video_url = serializers.SerializerMethodField()

    class Meta:
        model = StarlinkFaqInfos
        fields = '__all__'
        expandable_fields = {
            'type_question_id': J_StarlinkFaqTypeQuestionSerializer,
        }

    def get_path_image_url(self, obj):
        if obj.path_image:
            request = self.context.get('request')
            return request.build_absolute_uri(obj.path_image.url) if request else obj.path_image.url
        return None

    def get_path_video_url(self, obj):
        if obj.path_video:
            request = self.context.get('request')
            return request.build_absolute_uri(obj.path_video.url) if request else obj.path_video.url
        return None


class I_StarlinkFaqInfosSerializer(serializers.ModelSerializer):
    path_image = serializers.FileField(required=False, allow_null=True)
    path_video = serializers.FileField(required=False, allow_null=True)

    class Meta:
        model = StarlinkFaqInfos
        fields = '__all__'
        extra_kwargs = {'id': {'read_only': True}}
