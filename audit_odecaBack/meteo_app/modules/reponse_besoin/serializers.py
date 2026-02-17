"""
Author: Generated
description: Serializers for reponse_besoin
Date: 2026-02-17
"""

from rest_framework import serializers
from .models import ReponseBesoin


class ReponseBesoinSerializer(serializers.ModelSerializer):
    """Serializer pour la lecture avec expand support"""
    
    # Champs expand
    id_remonte_details = serializers.SerializerMethodField()
    id_besoin_details = serializers.SerializerMethodField()
    
    class Meta:
        model = ReponseBesoin
        fields = '__all__'
        read_only_fields = ['id', 'created_at']
    
    def get_id_remonte_details(self, obj):
        """Retourne les détails de la remontée si expand=id_remonte"""
        request = self.context.get('request')
        if not request or 'id_remonte' not in request.query_params.get('expand', ''):
            return None
        
        if obj.id_remonte:
            from django.db import connection
            with connection.cursor() as cursor:
                cursor.execute(
                    '''SELECT id, id_type, code_alerte, nombre, id_acteur, 
                       commentaire, created_at 
                       FROM meteo.remonte_pilier WHERE id = %s''',
                    [obj.id_remonte]
                )
                row = cursor.fetchone()
                if row:
                    return {
                        'id': row[0],
                        'id_type': row[1],
                        'code_alerte': row[2],
                        'nombre': row[3],
                        'id_acteur': row[4],
                        'commentaire': row[5],
                        'created_at': row[6]
                    }
        return None
    
    def get_id_besoin_details(self, obj):
        """Retourne les détails du besoin prioritaire si expand=id_besoin"""
        request = self.context.get('request')
        if not request or 'id_besoin' not in request.query_params.get('expand', ''):
            return None
        
        if obj.id_besoin:
            from django.db import connection
            with connection.cursor() as cursor:
                cursor.execute(
                    'SELECT id, label, description FROM meteo.meteo_priority_needs WHERE id = %s',
                    [obj.id_besoin]
                )
                row = cursor.fetchone()
                if row:
                    return {
                        'id': row[0],
                        'label': row[1],
                        'description': row[2]
                    }
        return None
    
    def to_representation(self, instance):
        """Supprimer les champs expand non demandés"""
        data = super().to_representation(instance)
        request = self.context.get('request')
        
        if request:
            expand_param = request.query_params.get('expand', '')
            if 'id_remonte' not in expand_param:
                data.pop('id_remonte_details', None)
            if 'id_besoin' not in expand_param:
                data.pop('id_besoin_details', None)
        
        return data


class InsertReponseBesoinSerializer(serializers.ModelSerializer):
    """Serializer pour création/modification"""
    
    class Meta:
        model = ReponseBesoin
        fields = ['id_remonte', 'id_besoin']
    
    def validate(self, data):
        """Valide que la combinaison remontée/besoin n'existe pas déjà"""
        id_remonte = data.get('id_remonte')
        id_besoin = data.get('id_besoin')
        
        # Vérifier si cette combinaison existe déjà (sauf pour l'update)
        if not self.instance:  # Création uniquement
            exists = ReponseBesoin.objects.filter(
                id_remonte=id_remonte,
                id_besoin=id_besoin
            ).exists()
            
            if exists:
                raise serializers.ValidationError(
                    "Cette réponse au besoin existe déjà pour cette remontée"
                )
        
        return data


class ReponseBesoinSummarySerializer(serializers.ModelSerializer):
    """Serializer résumé"""
    
    class Meta:
        model = ReponseBesoin
        fields = ['id', 'id_remonte', 'id_besoin', 'created_at']
