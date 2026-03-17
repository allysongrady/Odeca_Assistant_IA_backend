from rest_framework import serializers
from .models import starlink_notification_client_proforma


class StarinkNotificationClientProformaSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_notification_client_proforma
        fields = '__all__'


class StarinkNotificationClientProformaCreateSerializer(serializers.Serializer):
    id_proforma_client = serializers.IntegerField()
    userid = serializers.IntegerField(required=False, allow_null=True)
    email = serializers.EmailField(required=False, allow_null=True, allow_blank=True)
    document = serializers.FileField(required=False, allow_null=True)
