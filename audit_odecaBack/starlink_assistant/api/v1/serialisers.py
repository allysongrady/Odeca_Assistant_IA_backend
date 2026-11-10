from rest_framework import serializers

from starlink_assistant.models import AssistantConversation, AssistantMessage


class AssistantConversationInputSerializer(serializers.Serializer):
    question = serializers.CharField(allow_blank=False, trim_whitespace=True)
    conversation_id = serializers.IntegerField(required=False, min_value=1)


class AssistantMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = AssistantMessage
        fields = ["id", "role", "content", "created_at"]


class AssistantConversationListSerializer(serializers.ModelSerializer):
    class Meta:
        model = AssistantConversation
        fields = ["id", "title", "created_at", "updated_at"]


class AssistantConversationDetailSerializer(AssistantConversationListSerializer):
    messages = AssistantMessageSerializer(many=True, read_only=True)

    class Meta(AssistantConversationListSerializer.Meta):
        fields = AssistantConversationListSerializer.Meta.fields + ["messages"]