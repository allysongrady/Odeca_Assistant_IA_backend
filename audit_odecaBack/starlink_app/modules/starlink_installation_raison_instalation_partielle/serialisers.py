from rest_framework import serializers

from rest_flex_fields.serializers import FlexFieldsModelSerializer
from starlink_app.modules.starlink_installation_raisons_insta_partielle.serialisers import I_StarlinkInstallationRaisonsInstaPartielleSerializer
from starlink_app.modules.starlink_installation.serialisers import J_starlink_installationSerializer
from .models import starlink_installation_raison_instalation_partielle


# class I_starlink_installation_technicienSerializer(FlexFieldsModelSerializer):
class J_StarlinkInstallationRaisonInstalationPartielleSerializer(FlexFieldsModelSerializer):
    starlink_installation_id=serializers.PrimaryKeyRelatedField(read_only=True)
    id_raison_insta_partielle=serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = starlink_installation_raison_instalation_partielle
        fields = '__all__'
        expandable_fields = {
            'starlink_installation_id': J_starlink_installationSerializer,
            'id_raison_insta_partielle': I_StarlinkInstallationRaisonsInstaPartielleSerializer,
            
        }

class I_StarlinkInstallationRaisonInstalationPartielleSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = starlink_installation_raison_instalation_partielle
        fields = "__all__"