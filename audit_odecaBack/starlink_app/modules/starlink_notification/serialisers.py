from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import starlink_notification
from gestionUtilisateur.modules.admin_user.serialisers import I_AdminUserSerializer2


class J_starlink_notificationSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = starlink_notification
        fields = '__all__'
        expandable_fields = {
            'id_user': I_AdminUserSerializer2
        }

class I_starlink_notificationSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = starlink_notification
        fields = '__all__'