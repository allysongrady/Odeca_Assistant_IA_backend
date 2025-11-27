from rest_framework import serializers
from .models import user_api_key
from rest_flex_fields import FlexFieldsModelSerializer

class user_api_keySerializers(serializers.ModelSerializer):
    class Meta:
        model=user_api_key
        fields="__all__"
        
class I_user_api_keySerializers(FlexFieldsModelSerializer):
    class Meta:
        model=user_api_key
        fields="__all__"