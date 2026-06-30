"""
Author: franssen <franssen@mediabox.bi>
description: Serializers for MeteoTypeActeur
Date: 2026-02-16
"""

from rest_framework import serializers
from .models import act_actor


class act_actorDistanceSerializer(serializers.ModelSerializer):
    # Champ calculé à la volée par la requête SQL brute
    distance_km = serializers.FloatField(read_only=True)

    class Meta:
        model = act_actor
        # On reprend tous les champs essentiels de l'acteur + la distance
        fields = [
            'id', 'category_id', 'actor_type_id', 'code', 'full_name', 
            'first_name', 'last_name', 'status', 'latitude', 'longitude', 
            'phone1', 'phone2', 'email', 'distance_km'
        ]

class act_actorSerializer(serializers.ModelSerializer):
    class Meta:
        model = act_actor
        fields = "__all__"
        depth = 1


class Insertact_actorSerializer(serializers.ModelSerializer):
    class Meta:
        model = act_actor
        fields = "__all__"
        read_only_fields = ["category_id", "created_at"]