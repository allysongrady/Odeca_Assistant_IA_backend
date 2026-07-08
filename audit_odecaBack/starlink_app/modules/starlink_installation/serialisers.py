from rest_framework import serializers

from starlink_app.modules.starlink_installation_secteur_activite.serialisers import StarlinkInstallationSecteurActiviteSerializer
from starlink_app.modules.starlink_type_abonnement.serialisers import StarlinkTypeAbonnementSerializer
from starlink_app.modules.starlink_client_kit_abonnement.serialisers import StarlinkClientKitAbonnement
from .models import starlink_installation
from rest_flex_fields.serializers import FlexFieldsModelSerializer
# from starlink_app.modules.starlink_support_appel_canal.serialisers import I_starlink_support_appel_canalSerializer



from starlink_app.modules.starlink_installation_json.serialisers import starlink_installation_jsonSerializer

from localisation_app.modules.provinces.serialisers import provinces_oldSerializers
from localisation_app.modules.communes.serialisers import communes_oldSerializers
from localisation_app.modules.zones.serialisers import zones_oldSerializers
from localisation_app.modules.collines.serialisers import collines_oldSerializers

from starlink_app.modules.starlink_type_kit.serialisers import StarlinkTypeKitSerializer
from starlink_app.modules.starlink.starlink_api import getonline_kits


class J_starlink_installationSerializer(FlexFieldsModelSerializer):
    online_device = serializers.SerializerMethodField()
    province_id=serializers.PrimaryKeyRelatedField(read_only=True)
    commune_id=serializers.PrimaryKeyRelatedField(read_only=True)
    zone_id=serializers.PrimaryKeyRelatedField(read_only=True)
    colline_id=serializers.PrimaryKeyRelatedField(read_only=True)
    
    type_kit_id=serializers.PrimaryKeyRelatedField(read_only=True)
    type_abonnement_id=serializers.PrimaryKeyRelatedField(read_only=True)
    id_secteur_activite=serializers.PrimaryKeyRelatedField(read_only=True)
    distance_km = serializers.FloatField(read_only=True)
    
    def get_online_device(self, obj):
        numero_kit = obj.numero_kit

        if not numero_kit:
            return False

        kit = StarlinkClientKitAbonnement.objects.filter(numero_kit=numero_kit).first()

        if not kit:
            return False

        return getonline_kits(kit.device_id)
 
    class Meta:
        model = starlink_installation
        fields = '__all__'
        expandable_fields = {
        'province_id': provinces_oldSerializers,
        'commune_id': communes_oldSerializers,
        'zone_id': zones_oldSerializers,
        'colline_id': collines_oldSerializers,
        
        'type_abonnement_id': StarlinkTypeAbonnementSerializer,
        'type_kit_id': StarlinkTypeKitSerializer,
        'id_secteur_activite': StarlinkInstallationSecteurActiviteSerializer,
     
            }

class I_starlink_installationSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = starlink_installation
        fields = "__all__"