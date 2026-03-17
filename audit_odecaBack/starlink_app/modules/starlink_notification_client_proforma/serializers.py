from rest_framework import serializers
from .models import starlink_notification_client_proforma


class StarinkNotificationClientProformaSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_notification_client_proforma
        fields = '__all__'


class StarinkNotificationClientProformaCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_notification_client_proforma
        fields = [
            'id_proforma_client', 'userid', 'sujet', 'body',
            'document_path', 'email'
        ]
