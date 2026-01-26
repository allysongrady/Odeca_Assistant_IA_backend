from rest_framework import serializers
from .models import test_user

class test_userSerializers(serializers.ModelSerializer):
    class Meta:
        model=test_user
        fields = "__all__"
    
class I_test_userSerializers(serializers.ModelSerializer):
    class Meta:
        model=test_user
        fields="__all__"