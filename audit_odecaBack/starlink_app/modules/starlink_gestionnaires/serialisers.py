from rest_framework import serializers
from rest_flex_fields.serializers import FlexFieldsModelSerializer

from .models import StarlinkGestionnaires
from gestionUtilisateur.modules.admin_user.serialisers import I_AdminUserSerializer2


class J_StarlinkGestionnairesSerializer(FlexFieldsModelSerializer):
    user_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = StarlinkGestionnaires
        fields = "__all__"
        expandable_fields = {
            "user_id": I_AdminUserSerializer2,
        }


class I_StarlinkGestionnairesSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = StarlinkGestionnaires
        fields = "__all__"