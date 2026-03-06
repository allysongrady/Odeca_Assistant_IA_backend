from rest_framework import serializers
from .models import starlink_installation_technicien
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from starlink_app.modules.starlink_installation.serialisers import J_starlink_installationSerializer
from gestionUtilisateur.modules.admin_user.serialisers import J_AdminUserSerializer2

class J_starlink_installation_technicienSerializer(FlexFieldsModelSerializer):
    installation_id=serializers.PrimaryKeyRelatedField(read_only=True)
    id_technicien=serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = starlink_installation_technicien
        fields = '__all__'
        expandable_fields = {
            'installation_id': J_starlink_installationSerializer,
            'id_technicien': J_AdminUserSerializer2,
            
        }

class I_starlink_installation_technicienSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = starlink_installation_technicien
        fields = "__all__"