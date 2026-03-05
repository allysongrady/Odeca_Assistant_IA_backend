from rest_framework import serializers
from .models import starlink_installation
from rest_flex_fields.serializers import FlexFieldsModelSerializer
# from starlink_app.modules.starlink_support_appel_canal.serialisers import I_starlink_support_appel_canalSerializer



from starlink_app.modules.starlink_installation_json.serialisers import starlink_installation_jsonSerializer

from localisation_app.modules.provinces.serialisers import provincesSerializers
from localisation_app.modules.communes.serialisers import communesSerializers
from localisation_app.modules.zones.serialisers import zonesSerializers
from localisation_app.modules.collines.serialisers import collinesSerializers


class J_starlink_installationSerializer(FlexFieldsModelSerializer):
   
    province_id=serializers.PrimaryKeyRelatedField(read_only=True)
    commune_id=serializers.PrimaryKeyRelatedField(read_only=True)
    zone_id=serializers.PrimaryKeyRelatedField(read_only=True)
    colline_id=serializers.PrimaryKeyRelatedField(read_only=True)
 
    class Meta:
        model = starlink_installation
        fields = '__all__'
        expandable_fields = {
        'province_id': provincesSerializers,
        'commune_id': communesSerializers,
        'zone_id': zonesSerializers,
        'colline_id': collinesSerializers,

     
            }

class I_starlink_installationSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = starlink_installation
        fields = "__all__"