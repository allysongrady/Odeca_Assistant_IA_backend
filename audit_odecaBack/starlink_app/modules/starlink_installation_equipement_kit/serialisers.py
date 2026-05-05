from rest_framework import serializers

from starlink_app.modules.starlink_installation_equipement.serialisers import I_StarlinkInstallationEquipementSerializer
from starlink_app.modules.starlink_installation.serialisers import J_starlink_installationSerializer
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from .models import starlink_installation_equipement_kit

class J_StarlinkInstallationEquipementKitSerializer(FlexFieldsModelSerializer):
    installation_starlink_id=serializers.PrimaryKeyRelatedField(read_only=True)
    id_equipement=serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = starlink_installation_equipement_kit
        fields = '__all__'
        expandable_fields = {
            'installation_starlink_id': J_starlink_installationSerializer,
            'id_equipement': I_StarlinkInstallationEquipementSerializer,
            
        }

class I_StarlinkInstallationEquipementKitSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_installation_equipement_kit
        fields = '__all__'