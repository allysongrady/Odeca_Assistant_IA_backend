from rest_framework import serializers
from rest_flex_fields.serializers import FlexFieldsModelSerializer

from .models import starlink_contact_sens

class J_StarlinkContactSensSerializer(FlexFieldsModelSerializer):
   
    class Meta:
        model = starlink_contact_sens
        fields = "__all__"
        

class I_StarlinkContactSensSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = starlink_contact_sens
        fields = "__all__"