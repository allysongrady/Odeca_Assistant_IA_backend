from rest_framework import serializers

from starlink_app.modules.starlink_type_abonnement.serialisers import StarlinkTypeAbonnementSerializer

from .models import sites_spidernet
from rest_flex_fields.serializers import FlexFieldsModelSerializer




from localisation_app.modules.provinces.serialisers import provinces_oldSerializers
from localisation_app.modules.communes.serialisers import communes_oldSerializers
from localisation_app.modules.zones.serialisers import zones_oldSerializers
from localisation_app.modules.collines.serialisers import collines_oldSerializers



class J_sites_spidernetSerializer(FlexFieldsModelSerializer):
    # province_id=serializers.PrimaryKeyRelatedField(read_only=True)
    # commune_id=serializers.PrimaryKeyRelatedField(read_only=True)
    # zone_id=serializers.PrimaryKeyRelatedField(read_only=True)
    # colline_id=serializers.PrimaryKeyRelatedField(read_only=True)
    distance_km = serializers.FloatField(read_only=True)
    
    
 
    class Meta:
        model = sites_spidernet
        fields = '__all__'
        expandable_fields = {
        # 'province_id': provinces_oldSerializers,
        # 'commune_id': communes_oldSerializers,
        # 'zone_id': zones_oldSerializers,
        # 'colline_id': collines_oldSerializers,
     
            }

class I_sites_spidernetSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = sites_spidernet
        fields = "__all__"