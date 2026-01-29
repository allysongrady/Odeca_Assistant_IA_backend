from rest_framework import serializers
from .models import starlink_notification_request
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from starlink_app.modules.starlink_type_notification.serialisers import Insertstarlink_type_notificationSerializer
from starlink_app.modules.starlink_echeance.serialisers import I_StarlinkEcheanceSerializer
from gestionUtilisateur.modules.admin_user.serialisers import I_AdminUserSerializer2
class J_starlink_notification_requestSerializer(FlexFieldsModelSerializer):
    echeance_id=serializers.PrimaryKeyRelatedField(read_only=True)
    type_notification_id=serializers.PrimaryKeyRelatedField(read_only=True)
    user_id=serializers.PrimaryKeyRelatedField(read_only=True)
    
    class Meta:
        model = starlink_notification_request
        fields = '__all__'
        expandable_fields = {
            'type_notification_id': Insertstarlink_type_notificationSerializer,
            'echeance_id': I_StarlinkEcheanceSerializer,
            'user_id': I_AdminUserSerializer2,
        }

class I_starlink_notification_requestSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = starlink_notification_request
        fields = "__all__"