from rest_framework import serializers
from .models import starlink_survey
from rest_flex_fields.serializers import FlexFieldsModelSerializer
# from starlink_app.modules.starlink_support_appel_canal.serialisers import I_starlink_support_appel_canalSerializer



from starlink_app.modules.starlink_survey_obstacle_trouve.serialisers import Insertstarlink_survey_obstacle_trouveSerializer
from starlink_app.modules.starlink_survey_json.serialisers import starlink_survey_jsonSerializer
from starlink_app.modules.starlink_survey_emplacement_kit.serialisers import starlink_survey_emplacement_kitSerializer
from starlink_app.modules.starlink_survey_travaux_requis.serialisers import starlink_survey_travaux_requisSerializer
from starlink_app.modules.starlink_survey_raison_migration_starlink.serialisers import starlink_survey_raison_migration_starlinkSerializer
from starlink_app.modules.starlink_survey_fournisseur_acces_internet.serialisers import starlink_survey_fournisseur_acces_internetSerializer
from starlink_app.modules.starlink_survey_technologie_utilise.serialisers import starlink_survey_technologie_utiliseSerializer

from localisation_app.modules.provinces.serialisers import provinces_oldSerializers
from localisation_app.modules.communes.serialisers import communes_oldSerializers
from localisation_app.modules.zones.serialisers import zones_oldSerializers
from localisation_app.modules.collines.serialisers import collines_oldSerializers


class J_starlink_surveySerializer(FlexFieldsModelSerializer):
   
    visibilite_id=serializers.PrimaryKeyRelatedField(read_only=True)
    travail_id=serializers.PrimaryKeyRelatedField(read_only=True)
    province_id=serializers.PrimaryKeyRelatedField(read_only=True)
    commune_id=serializers.PrimaryKeyRelatedField(read_only=True)
    zone_id=serializers.PrimaryKeyRelatedField(read_only=True)
    colline_id=serializers.PrimaryKeyRelatedField(read_only=True)
    obtacle_id=serializers.PrimaryKeyRelatedField(read_only=True)
    obtacle_trouve_id=serializers.PrimaryKeyRelatedField(read_only=True)
    emplacement_id=serializers.PrimaryKeyRelatedField(read_only=True)
    securite_id=serializers.PrimaryKeyRelatedField(read_only=True)
    travaux_id=serializers.PrimaryKeyRelatedField(read_only=True)
    id_json=serializers.CharField(read_only=True)
    acces_dispose_id=serializers.PrimaryKeyRelatedField(read_only=True)
    fournisseur_id=serializers.PrimaryKeyRelatedField(read_only=True)   
    technologie_utilise_id=serializers.PrimaryKeyRelatedField(read_only=True)
    raison_migration_starlink_id=serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model = starlink_survey
        fields = '__all__'
        expandable_fields = {
        'province_id': provinces_oldSerializers,
        'commune_id': communes_oldSerializers,
        'zone_id': zones_oldSerializers,
        'colline_id': collines_oldSerializers,
        
        'emplacement_id': starlink_survey_emplacement_kitSerializer,
        'id_json': starlink_survey_jsonSerializer,
        'obtacle_trouve_id': Insertstarlink_survey_obstacle_trouveSerializer,
        'travaux_id': starlink_survey_travaux_requisSerializer,
        'raison_migration_starlink_id': starlink_survey_raison_migration_starlinkSerializer,
        'fournisseur_id': starlink_survey_fournisseur_acces_internetSerializer,
        'technologie_utilise_id': starlink_survey_technologie_utiliseSerializer,
            }

class I_starlink_surveySerializer(FlexFieldsModelSerializer):
    class Meta:
        model = starlink_survey
        fields = "__all__"