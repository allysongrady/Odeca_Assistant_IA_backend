from rest_framework import serializers
from .models import starlink_proforma_accessoire


class StarlinkProformaAccessoireSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_proforma_accessoire
        fields = '__all__'
