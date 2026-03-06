from rest_framework import serializers

from starlink_app.modules.starlink_installation.serialisers import J_starlink_installationSerializer
from .models import starlink_installation_validation_kit
from rest_flex_fields.serializers import FlexFieldsModelSerializer

from starlink_app.modules.starlink_installation_validation.serialisers import starlink_installation_validationSerializer



class J_starlink_installation_validation_kitSerializer(FlexFieldsModelSerializer):
    installation_starlink_id=serializers.PrimaryKeyRelatedField(read_only=True)
    id_validation=serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = starlink_installation_validation_kit
        fields = '__all__'
        expandable_fields = {
            'installation_starlink_id': J_starlink_installationSerializer,
            'id_validation': starlink_installation_validationSerializer,
            
        }

class I_starlink_installation_validation_kitSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = starlink_installation_validation_kit
        fields = "__all__"