from rest_framework import serializers
from .models import admin_profil_user
from rest_flex_fields import FlexFieldsModelSerializer
class admin_profil_userSerializers(serializers.ModelSerializer):
    
    class Meta:
        model=admin_profil_user
        fields="__all__"
class I_admin_profil_userSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=admin_profil_user
        fields="__all__"