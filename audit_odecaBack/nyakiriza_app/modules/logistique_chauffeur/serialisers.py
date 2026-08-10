# serializers.py
from rest_framework import serializers

from rest_flex_fields.serializers import FlexFieldsModelSerializer
from .models import logistique_chauffeur


class LogistiqueChauffeurSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = logistique_chauffeur
        fields = "__all__"


class insertLogistiqueChauffeurSerializers(FlexFieldsModelSerializer):
    class Meta:
        model = logistique_chauffeur
        fields = "__all__"