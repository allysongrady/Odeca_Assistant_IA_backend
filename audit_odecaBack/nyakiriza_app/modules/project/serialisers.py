from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import project
from ..bailleur.serialisers import J_bailleurSerializer
from ..site_status.serialisers import J_site_statusSerializer
from starlink_app.modules.starlink_client.serialisers import J_StarlinkClientSerializer

class J_projectSerializer(FlexFieldsModelSerializer):
    bailleur_id = serializers.PrimaryKeyRelatedField(read_only=True)
    statut_id = serializers.PrimaryKeyRelatedField(read_only=True)
    client_id = serializers.PrimaryKeyRelatedField(read_only=True)


    class Meta:
        model = project
        fields = '__all__'
        expandable_fields = {
            'bailleur_id': J_bailleurSerializer,
            'statut_id': J_site_statusSerializer,
            'client_id': J_StarlinkClientSerializer,

        }

class I_projectSerializer(serializers.ModelSerializer):
    class Meta:
        model = project
        fields = '__all__'
