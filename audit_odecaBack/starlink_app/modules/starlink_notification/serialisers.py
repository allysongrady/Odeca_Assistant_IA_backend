from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import *
from starlink_app.modules.starlink_client.serialisers import J_StarlinkClientSerializer

#----------------------------------------------------------------------------
class J_starlink_notification_10_jr_avantSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = starlink_notification_10_jr_avant
        fields = '__all__'
        expandable_fields = {
            'id_client': J_StarlinkClientSerializer
        }

class I_starlink_notification_10_jr_avantSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = starlink_notification_10_jr_avant
        fields = '__all__'

#----------------------------------------------------------------------------
class J_starlink_notification_5_jr_avantSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = starlink_notification_5_jr_avant
        fields = '__all__'
        expandable_fields = {
            'id_client': J_StarlinkClientSerializer
        }

class I_starlink_notification_5_jr_avantSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = starlink_notification_5_jr_avant
        fields = '__all__'

#----------------------------------------------------------------------------
class J_starlink_notification_13_jr_apresSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = starlink_notification_13_jr_apres
        fields = '__all__'
        expandable_fields = {
            'id_client': J_StarlinkClientSerializer
        }

class I_starlink_notification_13_jr_apresSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = starlink_notification_13_jr_apres
        fields = '__all__'