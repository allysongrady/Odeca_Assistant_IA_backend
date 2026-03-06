from rest_framework import serializers
from .models import starlink_support_client_request
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from starlink_app.modules.starlink_support_appel_canal.serialisers import I_starlink_support_appel_canalSerializer
from starlink_app.modules.starlink_client.serialisers import J_StarlinkClientSerializer
from gestionUtilisateur.modules.admin_user.serialisers import I_AdminUserSerializer2
from starlink_app.modules.starlink_canaux.serialisers import I_StarlinkCanauxSerializer
from starlink_app.modules.starlink_support_status.serialisers import I_starlink_support_statusSerializer

class J_starlink_support_client_requestSerializer(FlexFieldsModelSerializer):
    client_id=serializers.PrimaryKeyRelatedField(read_only=True)
    appel_canal_id=serializers.PrimaryKeyRelatedField(read_only=True)
    user_id=serializers.PrimaryKeyRelatedField(read_only=True)
    canal_connaissance_id=serializers.PrimaryKeyRelatedField(read_only=True)
    statut=serializers.PrimaryKeyRelatedField(read_only=True)
    
    class Meta:
        model = starlink_support_client_request
        fields = '__all__'
        expandable_fields = {
            'client_id': J_StarlinkClientSerializer,
            'appel_canal_id': I_starlink_support_appel_canalSerializer,
            'user_id': I_AdminUserSerializer2,
            'canal_connaissance_id': I_StarlinkCanauxSerializer,
            'statut': I_starlink_support_statusSerializer,
        }

class I_starlink_support_client_requestSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = starlink_support_client_request
        fields = "__all__"