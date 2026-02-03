from rest_framework import serializers
from .models import starlink_survey
from rest_flex_fields.serializers import FlexFieldsModelSerializer
# from starlink_app.modules.starlink_support_appel_canal.serialisers import I_starlink_support_appel_canalSerializer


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
            # 'client_id': J_StarlinkClientSerializer,
            # 'appel_canal_id': I_starlink_support_appel_canalSerializer,
            # 'user_id': I_AdminUserSerializer2,
            # 'canal_connaissance_id': I_StarlinkCanauxSerializer,
        }

class I_starlink_surveySerializer(FlexFieldsModelSerializer):
    class Meta:
        model = starlink_survey
        fields = "__all__"