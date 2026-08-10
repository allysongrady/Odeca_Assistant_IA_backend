from rest_framework import serializers
from rest_flex_fields.serializers import FlexFieldsModelSerializer

from .models import StatutCommande


class StatutCommandeSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = StatutCommande
        fields = "__all__"
