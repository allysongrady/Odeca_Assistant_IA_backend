from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import starlink_kit_contenu_box
from ..starlink_type_kit.serialisers import StarlinkTypeKitSerializer

class J_starlink_kit_contenu_boxSerializer(FlexFieldsModelSerializer):
    type_kit_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = starlink_kit_contenu_box
        fields = '__all__'
        expandable_fields = {
            'type_kit_id': StarlinkTypeKitSerializer,
        }

class I_starlink_kit_contenu_boxSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_kit_contenu_box
        fields = '__all__'
