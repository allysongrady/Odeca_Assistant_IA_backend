from rest_framework import serializers
from .models import starlink_support_client_request_detail
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from starlink_app.modules.starlink_support_sujet_demande.serialisers import I_starlink_support_sujet_demandeSerializer
from starlink_app.modules.starlink_support_client_request.serialisers import J_starlink_support_client_requestSerializer
from starlink_app.modules.starlink_action.serialisers import I_StarlinkActionSerializer

class J_starlink_support_client_request_detailSerializer(FlexFieldsModelSerializer):
    support_request_id=serializers.PrimaryKeyRelatedField(read_only=True)
    sujet_demande_id=serializers.PrimaryKeyRelatedField(read_only=True)
    action_id=serializers.PrimaryKeyRelatedField(read_only=True)
    
    class Meta:
        model = starlink_support_client_request_detail
        fields = '__all__'
        expandable_fields = {
            'support_request_id': J_starlink_support_client_requestSerializer,
            'sujet_demande_id': I_starlink_support_sujet_demandeSerializer,
            'action_id': I_StarlinkActionSerializer,
        }

class I_starlink_support_client_request_detailSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = starlink_support_client_request_detail
        fields = "__all__"