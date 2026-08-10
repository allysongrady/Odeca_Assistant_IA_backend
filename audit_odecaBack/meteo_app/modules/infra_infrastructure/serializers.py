"""
Author: franssen <franssen@mediabox.bi>
description: Serializers for meteo infrastructure module
Date: 2026-02-16
"""
from rest_framework import serializers

from localisation_app.modules.collines.serialisers import *
from localisation_app.modules.communes.serialisers import *
from localisation_app.modules.zones.serialisers import *
from meteo_app.modules.syst_provinces.serialisers import *
from .models import *
from ..meteo_infrastructure_type.serializers import *


from rest_framework import serializers
from .models import InfraInfrastructure

class InfraInfrastructureDistanceSerializer(serializers.ModelSerializer):
    # Champ calculé dynamiquement par la vue SQL
    distance_km = serializers.FloatField(read_only=True)

    class Meta:
        model = InfraInfrastructure
        fields = [
            'id', 'name', 'category', 'infra_type',
            'latitude', 'longitude', 
            'contact_first_name', 'contact_last_name', 'contact_phone', 'contact_email',
            'distance_km'
        ]

class InfraInfrastructureSerializer(serializers.ModelSerializer):
    infrastructure_type_id = serializers.PrimaryKeyRelatedField(read_only=True)
    province_id = serializers.PrimaryKeyRelatedField(read_only=True)
    commune_id = serializers.PrimaryKeyRelatedField(read_only=True)
    zone_id = serializers.PrimaryKeyRelatedField(read_only=True)
    colline_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = InfraInfrastructure
        fields = "__all__"
        expandable_fields = {
          'infrastructure_type_id': MeteoInfrastructureTypeSerializer(),
          'province_id': syst_provinces_serializer(),
          'commune_id': communesSerializers(),
          'zone_id': zonesSerializers(),
          'colline_id': collinesSerializers(),
          }




class InsertInfraInfrastructureSerializer(serializers.ModelSerializer):
    class Meta:
        model = InfraInfrastructure
        fields = "__all__"
