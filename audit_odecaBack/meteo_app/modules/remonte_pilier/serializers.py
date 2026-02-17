"""
Author: Generated
description: Serializers for remonte_pilier
Date: 2026-02-17
"""

from rest_framework import serializers
from .models import RemontePilier


class RemontePilierSerializer(serializers.ModelSerializer):
    """Serializer pour la lecture avec expand support"""
    
    # Champs expand
    id_type_details = serializers.SerializerMethodField()
    code_alerte_details = serializers.SerializerMethodField()
    id_acteur_details = serializers.SerializerMethodField()
    
    class Meta:
        model = RemontePilier
        fields = '__all__'
        read_only_fields = ['id', 'created_at']
    
    def get_id_type_details(self, obj):
        """Retourne les détails du type si expand=id_type"""
        request = self.context.get('request')
        if not request or 'id_type' not in request.query_params.get('expand', ''):
            return None
        
        if obj.id_type:
            from django.db import connection
            with connection.cursor() as cursor:
                cursor.execute(
                    'SELECT report_type_id, label FROM meteo.meteo_report_type WHERE report_type_id = %s',
                    [obj.id_type]
                )
                row = cursor.fetchone()
                if row:
                    return {'report_type_id': row[0], 'label': row[1]}
        return None
    
    def get_code_alerte_details(self, obj):
        """Retourne les détails de l'alerte si expand=code_alerte"""
        request = self.context.get('request')
        if not request or 'code_alerte' not in request.query_params.get('expand', ''):
            return None
        
        if obj.code_alerte:
            from django.db import connection
            with connection.cursor() as cursor:
                cursor.execute(
                    'SELECT id, code, label, type, statut FROM meteo.meteo_alert WHERE id = %s',
                    [obj.code_alerte]
                )
                row = cursor.fetchone()
                if row:
                    return {
                        'id': row[0],
                        'code': row[1],
                        'label': row[2],
                        'type': row[3],
                        'statut': row[4]
                    }
        return None
    
    def get_id_acteur_details(self, obj):
        """Retourne les détails de l'acteur si expand=id_acteur"""
        request = self.context.get('request')
        if not request or 'id_acteur' not in request.query_params.get('expand', ''):
            return None
        
        if obj.id_acteur:
            from django.db import connection
            with connection.cursor() as cursor:
                cursor.execute(
                    'SELECT acteur_id, nom, prenom, email, telephone FROM meteo.meteo_acteur WHERE acteur_id = %s',
                    [obj.id_acteur]
                )
                row = cursor.fetchone()
                if row:
                    return {
                        'acteur_id': row[0],
                        'nom': row[1],
                        'prenom': row[2],
                        'email': row[3],
                        'telephone': row[4]
                    }
        return None
    
    def to_representation(self, instance):
        """Supprimer les champs expand non demandés"""
        data = super().to_representation(instance)
        request = self.context.get('request')
        
        if request:
            expand_param = request.query_params.get('expand', '')
            if 'id_type' not in expand_param:
                data.pop('id_type_details', None)
            if 'code_alerte' not in expand_param:
                data.pop('code_alerte_details', None)
            if 'id_acteur' not in expand_param:
                data.pop('id_acteur_details', None)
        
        return data


class InsertRemontePilierSerializer(serializers.ModelSerializer):
    """Serializer pour création/modification"""
    
    class Meta:
        model = RemontePilier
        fields = [
            'id_type',
            'code_alerte',
            'nombre',
            'id_acteur',
            'path',
            'commentaire'
        ]
    
    def validate_nombre(self, value):
        """Valide que le nombre est positif"""
        if value < 0:
            raise serializers.ValidationError("Le nombre doit être positif ou zéro")
        return value


class RemontePilierSummarySerializer(serializers.ModelSerializer):
    """Serializer résumé"""
    
    class Meta:
        model = RemontePilier
        fields = [
            'id',
            'id_type',
            'code_alerte',
            'nombre',
            'id_acteur',
            'created_at'
        ]
