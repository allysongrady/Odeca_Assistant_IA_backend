from rest_framework import serializers
from .models import SystFonction
from rest_flex_fields.serializers import FlexFieldsModelSerializer

class I_SystFonctionSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = SystFonction
        fields = '__all__'
