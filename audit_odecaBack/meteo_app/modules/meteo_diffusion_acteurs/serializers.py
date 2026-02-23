"""
Author: franssen <franssen@mediabox.bi>
description: Serializers for MeteoDiffusionActeurs
Date: 2026-02-16
"""


from rest_framework import serializers
from localisation_app.modules.collines.serialisers import collinesSerializers
from localisation_app.modules.communes.serialisers import communesSerializers
from localisation_app.modules.zones.serialisers import zonesSerializers
from localisation_app.modules.provinces.serialisers import provincesSerializers
from rest_flex_fields.serializers import FlexFieldsModelSerializer

from .models import MeteoDiffusionActeurs

# Import des serializers liés (expand)
from meteo_app.modules.meteo_type_acteur.serializers import MeteoTypeActeurSerializer
from meteo_app.modules.meteo_diffusion_canal.serializers import MeteoDiffusionCanalSerializer


class MeteoDiffusionActeursSerializer(FlexFieldsModelSerializer):
    # FK en lecture seule (comme ton modèle ContactClient)
    type_acteur_id = serializers.PrimaryKeyRelatedField(read_only=True)
    province_id = serializers.PrimaryKeyRelatedField(read_only=True)
    commune_id = serializers.PrimaryKeyRelatedField(read_only=True)
    zone_id = serializers.PrimaryKeyRelatedField(read_only=True)
    colline_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = MeteoDiffusionActeurs
        fields = "__all__"
        expandable_fields = {
            # Métier diffusion CAP
            "type_acteur_id": MeteoTypeActeurSerializer,
            "canal_id": MeteoDiffusionCanalSerializer,

            # Localisation (critique pour ciblage EWS)
            "province_id": provincesSerializers,
            "commune_id": communesSerializers,
            "zone_id": zonesSerializers,
            "colline_id": collinesSerializers,
        }


class insertMeteoDiffusionActeursSerializers(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoDiffusionActeurs
        fields = "__all__"
