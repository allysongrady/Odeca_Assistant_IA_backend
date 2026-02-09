from rest_framework import serializers
from .models import starlink_proforma_client


class StarlinkProformaClientSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_proforma_client
        fields = '__all__'
