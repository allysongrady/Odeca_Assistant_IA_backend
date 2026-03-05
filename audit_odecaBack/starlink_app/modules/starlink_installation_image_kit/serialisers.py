from rest_framework import serializers
from .models import starlink_installation_image_kit
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from starlink_app.modules.starlink_installation.serialisers import J_starlink_installationSerializer

class J_starlink_installation_image_kitSerializer(FlexFieldsModelSerializer):
    id_installation=serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = starlink_installation_image_kit
        fields = '__all__'
        expandable_fields = {
            'id_installation': J_starlink_installationSerializer,
            
        }

class I_starlink_installation_image_kitSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = starlink_installation_image_kit
        fields = "__all__"