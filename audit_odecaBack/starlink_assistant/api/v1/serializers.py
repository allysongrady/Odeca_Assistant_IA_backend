from rest_framework import serializers


class ChatRequestSerializer(serializers.Serializer):
    message = serializers.CharField(
        min_length=1,
        max_length=10000,
        trim_whitespace=True,
    )

    conversation_id = serializers.CharField(
        required=False,
        allow_blank=False,
        max_length=128,
    )

    def validate_message(self, value):
        if not value.strip():
            raise serializers.ValidationError(
                "Le message ne peut pas être vide."
            )

        return value
