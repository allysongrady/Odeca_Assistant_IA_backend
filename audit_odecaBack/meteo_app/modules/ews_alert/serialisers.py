from rest_framework import serializers
from .models import *
class ews_rule_write_serializer(serializers.ModelSerializer):
    class Meta:
        model = ews_rule
        fields = "__all__"
