from rest_framework import serializers
from .models import starlink_support_status


class I_starlink_support_statusSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_support_status
        fields = '__all__'
