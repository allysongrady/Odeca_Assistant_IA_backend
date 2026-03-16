from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkAncienClientSpidernetFrauduleux
from gestionUtilisateur.modules.admin_user.serialisers import I_AdminUserSerializer2


class J_StarlinkAncienClientSpidernetFrauduleuxSerializer(FlexFieldsModelSerializer):
    user_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = StarlinkAncienClientSpidernetFrauduleux
        fields = '__all__'
        expandable_fields = {
            'user_id': I_AdminUserSerializer2,
        }


class I_StarlinkAncienClientSpidernetFrauduleuxSerializer(serializers.ModelSerializer):
    class Meta:
        model = StarlinkAncienClientSpidernetFrauduleux
        fields = '__all__'
