from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import sites
from nyakiriza_app.modules.project.serialisers import J_projectSerializer
from nyakiriza_app.modules.site_type.serialisers import J_site_typeSerializer
from nyakiriza_app.modules.source_energie.serialisers import J_source_energieSerializer
from nyakiriza_app.modules.site_status.serialisers import J_site_statusSerializer
from localisation_app.modules.provinces.serialisers import provincesSerializers
from localisation_app.modules.communes.serialisers import communesSerializers
from localisation_app.modules.zones.serialisers import zonesSerializers
from localisation_app.modules.collines.serialisers import collinesSerializers


class J_sitesSerializer(FlexFieldsModelSerializer):
    project_id = serializers.PrimaryKeyRelatedField(read_only=True)
    type_site_id = serializers.PrimaryKeyRelatedField(read_only=True)
    province_id = serializers.PrimaryKeyRelatedField(read_only=True)
    commune_id = serializers.PrimaryKeyRelatedField(read_only=True)
    zone_id = serializers.PrimaryKeyRelatedField(read_only=True)
    colline_id = serializers.PrimaryKeyRelatedField(read_only=True)
    source_energie_id = serializers.PrimaryKeyRelatedField(read_only=True)
    statut_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = sites
        fields = '__all__'
        expandable_fields = {
            'project_id': J_projectSerializer,
            'type_site_id': J_site_typeSerializer,
            'province_id': provincesSerializers,
            'commune_id': communesSerializers,
            'zone_id': zonesSerializers,
            'colline_id': collinesSerializers,
            'source_energie_id': J_source_energieSerializer,
            'statut_id': J_site_statusSerializer,
        }


class I_sitesSerializer(serializers.ModelSerializer):
    class Meta:
        model = sites
        fields = '__all__'
