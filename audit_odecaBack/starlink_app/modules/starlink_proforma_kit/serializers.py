from rest_framework import serializers
from .models import starlink_proforma_kit


class StarlinkProformaKitSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_proforma_kit
        fields = '__all__'
