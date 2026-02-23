"""
    Author: Franssen <franssen@mediabox.bi>
    Date: 2026-02-15
    Description: Serializer for meteo_alert table
"""
from rest_framework import serializers
from .models import MeteoAlert

class MeteoAlertSerializer(serializers.ModelSerializer):
    """Serializer pour la lecture avec détails de la mesure et expand support"""
    meteo_indicator_measure_id = serializers.SerializerMethodField()
    indicator_id = serializers.SerializerMethodField()
    province_id = serializers.SerializerMethodField()
    commune_id = serializers.SerializerMethodField()
    colline_id = serializers.SerializerMethodField()
    zone_id = serializers.SerializerMethodField()
    
    class Meta:
        model = MeteoAlert
        fields = '__all__'
    
    def _get_measure_data(self, obj):
        """Récupère les données de la mesure une seule fois"""
        if not hasattr(self, '_measure_cache'):
            self._measure_cache = {}
        
        if obj.id not in self._measure_cache:
            if obj.meteo_indicator_measure_id:
                from django.db import connection
                with connection.cursor() as cursor:
                    cursor.execute(
                        '''SELECT id, measured_at, rain1hmm, rain3hmm, quality, 
                           indicator_id, province_id, commune_id, colline_id, zone_id,
                           latitude, longitude, indicator_type_source_id, meteo_status_action_id,
                           start, "End", today, observeddate, created_at,
                           deviceid, observername, observerorg,
                           rain1hmode, rain1hintensity, rain1hvaluemm,
                           rain3hmode, rain3hintensity, rain3hvaluemm,
                           wind, meteocomment,
                           waterlevelclass, watermarkcm, riverrise30m, waterreacheshouses, roadcut, hydrocomment,
                           householdsaffected, peopledisplaced, injured, deaths, impactcomment,
                           photo1, photo2, audionote, videoclip,
                           localauthorityvalidated, authorityname, proposedindicatorlevel,
                           priority_needs_id, admin_id, est_diffuse, meteo_rule_id, pilier
                           FROM meteo.meteo_indicator_measure WHERE id = %s''',
                        [obj.meteo_indicator_measure_id]
                    )
                    row = cursor.fetchone()
                    if row:
                        self._measure_cache[obj.id] = {
                            'id': row[0],
                            'measured_at': row[1],
                            'rain1hmm': row[2],
                            'rain3hmm': row[3],
                            'quality': row[4],
                            'indicator_id': row[5],
                            'province_id': row[6],
                            'commune_id': row[7],
                            'colline_id': row[8],
                            'zone_id': row[9],
                            'latitude': row[10],
                            'longitude': row[11],
                            'indicator_type_source_id': row[12],
                            'meteo_status_action_id': row[13],
                            'start': row[14],
                            'end': row[15],
                            'today': row[16],
                            'observeddate': row[17],
                            'created_at': row[18],
                            'deviceid': row[19],
                            'observername': row[20],
                            'observerorg': row[21],
                            'rain1hmode': row[22],
                            'rain1hintensity': row[23],
                            'rain1hvaluemm': row[24],
                            'rain3hmode': row[25],
                            'rain3hintensity': row[26],
                            'rain3hvaluemm': row[27],
                            'wind': row[28],
                            'meteocomment': row[29],
                            'waterlevelclass': row[30],
                            'watermarkcm': row[31],
                            'riverrise30m': row[32],
                            'waterreacheshouses': row[33],
                            'roadcut': row[34],
                            'hydrocomment': row[35],
                            'householdsaffected': row[36],
                            'peopledisplaced': row[37],
                            'injured': row[38],
                            'deaths': row[39],
                            'impactcomment': row[40],
                            'photo1': row[41],
                            'photo2': row[42],
                            'audionote': row[43],
                            'videoclip': row[44],
                            'localauthorityvalidated': row[45],
                            'authorityname': row[46],
                            'proposedindicatorlevel': row[47],
                            'priority_needs_id': row[48],
                            'admin_id': row[49],
                            'est_diffuse': row[50],
                            'meteo_rule_id': row[51],
                            'pilier': row[52]
                        }
                    else:
                        self._measure_cache[obj.id] = None
            else:
                self._measure_cache[obj.id] = None
        
        return self._measure_cache[obj.id]
    
    def get_meteo_indicator_measure_id(self, obj):
        """Retourne les détails de la mesure si expand=meteo_indicator_measure_id"""
        request = self.context.get('request')
        expand_param = request.query_params.get('expand', '') if request else ''
        
        # Si expand n'est pas demandé, retourner juste l'ID
        if 'meteo_indicator_measure_id' not in expand_param:
            return obj.meteo_indicator_measure_id
        
        # Si expand est demandé, retourner les détails complets
        measure_data = self._get_measure_data(obj)
        if not measure_data:
            return obj.meteo_indicator_measure_id
        
        # Créer une copie des données de base
        result = dict(measure_data)
        
        # Gérer les expansions imbriquées (ex: meteo_indicator_measure_id.province_id)
        expand_parts = [part.strip() for part in expand_param.split(',')]
        
        for expand_part in expand_parts:
            if expand_part.startswith('meteo_indicator_measure_id.'):
                nested_field = expand_part.split('.', 1)[1]
                
                if nested_field == 'province_id' and result.get('province_id'):
                    from django.db import connection
                    with connection.cursor() as cursor:
                        cursor.execute(
                            'SELECT "PROVINCE_ID", "PROVINCE_NAME" FROM public.syst_provinces WHERE "PROVINCE_ID" = %s',
                            [result['province_id']]
                        )
                        row = cursor.fetchone()
                        if row:
                            result['province_id'] = {'id': row[0], 'name': row[1]}
                
                elif nested_field == 'commune_id' and result.get('commune_id'):
                    from django.db import connection
                    with connection.cursor() as cursor:
                        cursor.execute(
                            'SELECT "COMMUNE_ID", "COMMUNE_NAME" FROM public.syst_communes WHERE "COMMUNE_ID" = %s',
                            [result['commune_id']]
                        )
                        row = cursor.fetchone()
                        if row:
                            result['commune_id'] = {'id': row[0], 'name': row[1]}
                
                elif nested_field == 'zone_id' and result.get('zone_id'):
                    from django.db import connection
                    with connection.cursor() as cursor:
                        cursor.execute(
                            'SELECT "ZONE_ID", "ZONE_NAME" FROM public.syst_zones WHERE "ZONE_ID" = %s',
                            [result['zone_id']]
                        )
                        row = cursor.fetchone()
                        if row:
                            result['zone_id'] = {'id': row[0], 'name': row[1]}
                
                elif nested_field == 'indicator_id' and result.get('indicator_id'):
                    from django.db import connection
                    with connection.cursor() as cursor:
                        cursor.execute(
                            'SELECT id, code, label, unit FROM meteo.meteo_indicator WHERE id = %s',
                            [result['indicator_id']]
                        )
                        row = cursor.fetchone()
                        if row:
                            result['indicator_id'] = {
                                'id': row[0],
                                'code': row[1],
                                'label': row[2],
                                'unit': row[3]
                            }
        
        return result
    
    def get_indicator_id(self, obj):
        """Retourne l'indicator_id de la mesure si expand=indicator_id"""
        request = self.context.get('request')
        expand_param = request.query_params.get('expand', '') if request else ''
        
        if 'indicator_id' not in expand_param:
            return None
        
        measure_data = self._get_measure_data(obj)
        if not measure_data:
            return None
        
        indicator_id = measure_data.get('indicator_id')
        
        # Si on veut juste l'ID
        if expand_param == 'indicator_id':
            return indicator_id
        
        # Sinon, récupérer les détails de l'indicateur
        if indicator_id:
            from django.db import connection
            with connection.cursor() as cursor:
                cursor.execute(
                    'SELECT id, code, label, unit FROM meteo.meteo_indicator WHERE id = %s',
                    [indicator_id]
                )
                row = cursor.fetchone()
                if row:
                    return {
                        'id': row[0],
                        'code': row[1],
                        'label': row[2],
                        'unit': row[3]
                    }
        return indicator_id
    
    def get_province_id(self, obj):
        """Retourne la province de la mesure si expand=province_id"""
        request = self.context.get('request')
        expand_param = request.query_params.get('expand', '') if request else ''
        
        if 'province_id' not in expand_param:
            return None
        
        measure_data = self._get_measure_data(obj)
        if not measure_data:
            return None
        
        province_id = measure_data.get('province_id')
        
        if province_id:
            from django.db import connection
            with connection.cursor() as cursor:
                cursor.execute(
                    'SELECT "PROVINCE_ID", "PROVINCE_NAME" FROM public.syst_provinces WHERE "PROVINCE_ID" = %s',
                    [province_id]
                )
                row = cursor.fetchone()
                if row:
                    return {
                        'id': row[0],
                        'name': row[1]
                    }
        return province_id
    
    def get_commune_id(self, obj):
        """Retourne la commune de la mesure si expand=commune_id"""
        request = self.context.get('request')
        expand_param = request.query_params.get('expand', '') if request else ''
        
        if 'commune_id' not in expand_param:
            return None
        
        measure_data = self._get_measure_data(obj)
        if not measure_data:
            return None
        
        commune_id = measure_data.get('commune_id')
        
        if commune_id:
            from django.db import connection
            with connection.cursor() as cursor:
                cursor.execute(
                    'SELECT "COMMUNE_ID", "COMMUNE_NAME" FROM public.syst_communes WHERE "COMMUNE_ID" = %s',
                    [commune_id]
                )
                row = cursor.fetchone()
                if row:
                    return {
                        'id': row[0],
                        'name': row[1]
                    }
        return commune_id
    
    def get_colline_id(self, obj):
        """Retourne la colline de la mesure si expand=colline_id"""
        request = self.context.get('request')
        expand_param = request.query_params.get('expand', '') if request else ''
        
        if 'colline_id' not in expand_param:
            return None
        
        measure_data = self._get_measure_data(obj)
        if not measure_data:
            return None
        
        colline_id = measure_data.get('colline_id')
        
        if colline_id:
            from django.db import connection
            with connection.cursor() as cursor:
                cursor.execute(
                    'SELECT "COLLINE_ID", "COLLINE_NAME" FROM public.syst_collines WHERE "COLLINE_ID" = %s',
                    [colline_id]
                )
                row = cursor.fetchone()
                if row:
                    return {
                        'id': row[0],
                        'name': row[1]
                    }
        return colline_id
    
    def get_zone_id(self, obj):
        """Retourne la zone de la mesure si expand=zone_id"""
        request = self.context.get('request')
        expand_param = request.query_params.get('expand', '') if request else ''
        
        if 'zone_id' not in expand_param:
            return None
        
        measure_data = self._get_measure_data(obj)
        if not measure_data:
            return None
        
        zone_id = measure_data.get('zone_id')
        
        if zone_id:
            from django.db import connection
            with connection.cursor() as cursor:
                cursor.execute(
                    'SELECT "ZONE_ID", "ZONE_NAME" FROM public.syst_zones WHERE "ZONE_ID" = %s',
                    [zone_id]
                )
                row = cursor.fetchone()
                if row:
                    return {
                        'id': row[0],
                        'name': row[1]
                    }
        return zone_id


class InsertMeteoAlertSerializer(serializers.ModelSerializer):
    level = serializers.IntegerField(write_only=True, required=False)
    data = serializers.CharField(write_only=True, required=False)
    code = serializers.CharField(required=False, allow_blank=True, allow_null=True)  # Code optionnel, sera généré si absent
    
    class Meta:
        model = MeteoAlert
        fields = [
            'code', 
            'label', 
            'description', 
            'meteo_indicator_measure_id', 
            'statut', 
            'type',
            'multi_source',
            'confiance',
            'level',
            'data'
        ]
    
    def validate_statut(self, value):
        """Valide que le statut est un entier valide"""
        if not isinstance(value, int):
            raise serializers.ValidationError("Le statut doit être un nombre entier")
        return value
    
    def validate(self, attrs):
        """Génère automatiquement le code si non fourni, vide, ou si le code existe déjà"""
        import time
        import uuid
        
        code = attrs.get('code')
        
        # Si le code n'est pas fourni, est vide, est None, OU s'il existe déjà, générer un nouveau code
        if not code or code.strip() == '' or MeteoAlert.objects.filter(code=code).exists():
            # Générer un code unique en vérifiant qu'il n'existe pas déjà
            max_attempts = 10
            for attempt in range(max_attempts):
                # Utiliser UUID pour garantir l'unicité
                unique_id = str(uuid.uuid4())[:8]
                timestamp = int(time.time() * 1000)
                measure_id = attrs.get('meteo_indicator_measure_id', 0)
                
                # Générer un code unique
                new_code = f"ALT-{timestamp}-{measure_id}-{unique_id}"
                
                # Vérifier si le code existe déjà
                if not MeteoAlert.objects.filter(code=new_code).exists():
                    attrs['code'] = new_code
                    break
            else:
                # Si après max_attempts on n'a pas trouvé de code unique, lever une erreur
                raise serializers.ValidationError(
                    "Impossible de générer un code unique après plusieurs tentatives"
                )
        
        return attrs
    
    def create(self, validated_data):
        """Surcharge pour retirer les champs level et data avant la création"""
        # Retirer les champs qui ne sont pas dans le modèle
        validated_data.pop('level', None)
        validated_data.pop('data', None)
        
        # Créer l'instance normalement
        return super().create(validated_data)
    
    def update(self, instance, validated_data):
        """Surcharge pour retirer les champs level et data avant la mise à jour"""
        # Retirer les champs qui ne sont pas dans le modèle
        validated_data.pop('level', None)
        validated_data.pop('data', None)
        
        # Mettre à jour l'instance normalement
        return super().update(instance, validated_data)
