from rest_framework import serializers
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from .models import StarlinkRecouvrement
from ..starlink_type_recouvrement.serialisers import StarlinkTypeRecouvrementSerializer
from ..starlink_client.serialisers import J_StarlinkClientSerializer


class StarlinkRecouvrementSerializer(FlexFieldsModelSerializer):
    type_recouvrement_id = serializers.PrimaryKeyRelatedField(read_only=True)
    client_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = StarlinkRecouvrement
        fields = '__all__'
        expandable_fields = {
            'type_recouvrement_id': StarlinkTypeRecouvrementSerializer,
            'client_id': J_StarlinkClientSerializer,
        }


class InsertStarlinkRecouvrementSerializer(serializers.ModelSerializer):
    class Meta:
        model = StarlinkRecouvrement
        fields = '__all__'
        read_only_fields = ['created_at']
