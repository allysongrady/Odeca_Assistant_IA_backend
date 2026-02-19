"""
Author: Franssen <franssen@mediabox.bi>
description: Serializers for MeteoFieldRequest
Date: 2026-02-17
"""
from rest_framework import serializers
from .models import MeteoFieldRequest

from meteo_app.modules.meteo_acteur.models import MeteoActeur
from meteo_app.modules.meteo_indicator_measure.models import MeteoIndicatorMeasure
from localisation_app.modules.zones.models import syst_zones


ALLOWED_FORMATS = {"VIDEO", "AUDIO", "PHOTO", "DRONE"}


class MeteoFieldRequestSerializer(serializers.ModelSerializer):
    meteo_indicator_measure_id = serializers.SerializerMethodField()
    actor_id = serializers.SerializerMethodField()
    zone_id = serializers.SerializerMethodField()
    
    class Meta:
        model = MeteoFieldRequest
        fields = "__all__"
        depth = 0
    
    def get_meteo_indicator_measure_id(self, obj):
        """Retourne les détails de la mesure si expand=meteo_indicator_measure_id"""
        request = self.context.get('request')
        expand_param = request.query_params.get('expand', '') if request else ''
        
        # Si expand n'est pas demandé, retourner juste l'ID
        if 'meteo_indicator_measure_id' not in expand_param:
            return obj.meteo_indicator_measure_id
        
        # Si expand est demandé, retourner les détails complets
        if obj.meteo_indicator_measure_id:
            try:
                measure = MeteoIndicatorMeasure.objects.get(id=obj.meteo_indicator_measure_id)
                return {
                    'id': measure.id,
                    'indicator_id': measure.indicator_id,
                    'indicator_type_source_id': measure.indicator_type_source_id,
                    'meteo_status_action_id': measure.meteo_status_action_id,
                    'quality': measure.quality,
                    'province_id': measure.province_id,
                    'commune_id': measure.commune_id,
                    'zone_id': measure.zone_id,
                    'colline_id': measure.colline_id,
                    'latitude': measure.latitude,
                    'longitude': measure.longitude,
                    'measured_at': measure.measured_at,
                    'start': measure.start,
                    'end': measure.end,
                    'today': measure.today,
                    'observeddate': measure.observeddate,
                    'created_at': measure.created_at,
                    'deviceid': measure.deviceid,
                    'observername': measure.observername,
                    'observerorg': measure.observerorg,
                    'rain1hmode': measure.rain1hmode,
                    'rain1hmm': measure.rain1hmm,
                    'rain1hintensity': measure.rain1hintensity,
                    'rain1hvaluemm': measure.rain1hvaluemm,
                    'rain3hmode': measure.rain3hmode,
                    'rain3hmm': measure.rain3hmm,
                    'rain3hintensity': measure.rain3hintensity,
                    'rain3hvaluemm': measure.rain3hvaluemm,
                    'wind': measure.wind,
                    'meteocomment': measure.meteocomment,
                    'waterlevelclass': measure.waterlevelclass,
                    'watermarkcm': measure.watermarkcm,
                    'riverrise30m': measure.riverrise30m,
                    'waterreacheshouses': measure.waterreacheshouses,
                    'roadcut': measure.roadcut,
                    'hydrocomment': measure.hydrocomment,
                    'householdsaffected': measure.householdsaffected,
                    'peopledisplaced': measure.peopledisplaced,
                    'injured': measure.injured,
                    'deaths': measure.deaths,
                    'impactcomment': measure.impactcomment,
                    'photo1': measure.photo1,
                    'photo2': measure.photo2,
                    'audionote': measure.audionote,
                    'videoclip': measure.videoclip,
                    'localauthorityvalidated': measure.localauthorityvalidated,
                    'authorityname': measure.authorityname,
                    'proposedindicatorlevel': measure.proposedindicatorlevel,
                    'priority_needs_id': measure.priority_needs_id,
                    'admin_id': measure.admin_id,
                    'est_diffuse': measure.est_diffuse,
                    'meteo_rule_id': measure.meteo_rule_id,
                    'pilier': measure.pilier,
                }
            except MeteoIndicatorMeasure.DoesNotExist:
                return obj.meteo_indicator_measure_id
        
        return obj.meteo_indicator_measure_id
    
    def get_actor_id(self, obj):
        """Retourne les détails de l'acteur si expand=actor_id"""
        request = self.context.get('request')
        expand_param = request.query_params.get('expand', '') if request else ''
        
        # Si expand n'est pas demandé, retourner juste l'ID
        if 'actor_id' not in expand_param:
            return obj.actor_id
        
        # Si expand est demandé, retourner les détails complets
        if obj.actor_id:
            try:
                actor = MeteoActeur.objects.get(acteur_id=obj.actor_id)
                return {
                    'acteur_id': actor.acteur_id,
                    'nom': actor.nom,
                    'prenom': actor.prenom,
                    'telephone': actor.telephone,
                    'email': actor.email,
                }
            except MeteoActeur.DoesNotExist:
                return obj.actor_id
        
        return obj.actor_id
    
    def get_zone_id(self, obj):
        """Retourne les détails de la zone si expand=zone_id"""
        request = self.context.get('request')
        expand_param = request.query_params.get('expand', '') if request else ''
        
        # Si expand n'est pas demandé, retourner juste l'ID
        if 'zone_id' not in expand_param:
            return obj.zone_id
        
        # Si expand est demandé, retourner les détails complets
        if obj.zone_id:
            try:
                zone = syst_zones.objects.get(ZONE_ID=obj.zone_id)
                return {
                    'ZONE_ID': zone.ZONE_ID,
                    'ZONE_NAME': zone.ZONE_NAME,
                }
            except syst_zones.DoesNotExist:
                return obj.zone_id
        
        return obj.zone_id


class InsertMeteoFieldRequestSerializer(serializers.ModelSerializer):
    # actor_id = serializers.PrimaryKeyRelatedField(
    #     queryset=MeteoActeur.objects.all(),
    #     required=False,
    #     allow_null=True
    # )
    actor_id = serializers.IntegerField(required=False, allow_null=True)
    meteo_indicator_measure_id = serializers.IntegerField(required=False, allow_null=True)
    # zone_id = serializers.IntegerField(required=False, allow_null=True)
    zone_id = serializers.IntegerField(required=False, allow_null=True, read_only=True)


    # meteo_indicator_measure_id = serializers.PrimaryKeyRelatedField(
    #     queryset=MeteoIndicatorMeasure.objects.all(),
    #     required=False,
    #     allow_null=True
    # )
    # zone_id = serializers.PrimaryKeyRelatedField(
    #     queryset=syst_zones.objects.all(),
    #     required=False,
    #     allow_null=True
    # )

    formats = serializers.ListField(
        child=serializers.CharField(max_length=20),
        required=False,
        allow_empty=True,
        allow_null=True
    )

    pilier = serializers.IntegerField(min_value=0, max_value=2, required=False, default=0)

    message = serializers.CharField(required=True, allow_blank=False)

    class Meta:
        model = MeteoFieldRequest
        fields = "__all__"
        read_only_fields = ["id", "created_at"]

    def validate_formats(self, value):
        if value is None:
            return []
        normalized = []
        for f in value:
            if f is None:
                continue
            f2 = str(f).strip().upper()
            if not f2:
                continue
            if f2 not in ALLOWED_FORMATS:
                raise serializers.ValidationError(
                    f"Format invalide '{f}'. Valeurs autorisées: {sorted(ALLOWED_FORMATS)}"
                )
            normalized.append(f2)
        seen = set()
        out = []
        for x in normalized:
            if x not in seen:
                seen.add(x)
                out.append(x)
        return out


class BulkMeteoFieldRequestSerializer(serializers.Serializer):
    actor_ids = serializers.ListField(
        child=serializers.IntegerField(min_value=1),
        allow_empty=False
    )
    meteo_indicator_measure_id = serializers.IntegerField(min_value=1)
    # zone_id = serializers.IntegerField(min_value=1)

    pilier = serializers.IntegerField(min_value=0, max_value=2, required=False, default=0)

    formats = serializers.ListField(
        child=serializers.CharField(max_length=20),
        allow_empty=True,
        required=False,
        allow_null=True
    )
    message = serializers.CharField(required=True, allow_blank=False)

    def validate_actor_ids(self, value):
        return sorted(list(set(value)))

    def validate_formats(self, value):
        if value is None:
            return []
        normalized = []
        for f in value:
            if f is None:
                continue
            f2 = str(f).strip().upper()
            if not f2:
                continue
            if f2 not in ALLOWED_FORMATS:
                raise serializers.ValidationError(
                    f"Format invalide '{f}'. Valeurs autorisées: {sorted(ALLOWED_FORMATS)}"
                )
            normalized.append(f2)

        seen = set()
        out = []
        for x in normalized:
            if x not in seen:
                seen.add(x)
                out.append(x)
        return out