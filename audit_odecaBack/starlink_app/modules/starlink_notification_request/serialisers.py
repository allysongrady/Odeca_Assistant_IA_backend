from rest_framework import serializers
from .models import starlink_notification_request
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from starlink_app.modules.starlink_echeance.serialisers import Insertstarlink_echeanceSerializer
from starlink_app.modules.starlink_type_notification.serialisers import Insertstarlink_type_notificationSerializer

class J_starlink_notification_requestSerializer(FlexFieldsModelSerializer):
    echeanche_id=serializers.PrimaryKeyRelatedField(read_only=True)
    type_notification_id=serializers.PrimaryKeyRelatedField(read_only=True)
    
    class Meta:
        model = starlink_notification_request
        fields = '__all__'
        expandable_fields = {
            'echeanche_id': Insertstarlink_echeanceSerializer,
            'type_notification_id': Insertstarlink_type_notificationSerializer,
        }

class I_starlink_notification_requestSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_notification_request
        fields = "__all__"
        
    