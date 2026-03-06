from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkProgrammeMissionTerrain
from ..starlink_client.serialisers import J_StarlinkClientSerializer
from gestionUtilisateur.modules.admin_user.models import admin_user_new

class AdminUserSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = admin_user_new
        fields = [
            'admin_id', 'nom', 'prenom', 'log_in', 'email_pro', 'telephone',
            'photo', 'profil_id', 'fonction_id', 'is_active', 'code_societe',
            'is_superuser', 'date_create', 'color', 'client_id'
        ]


class J_StarlinkProgrammeMissionTerrainSerializer(FlexFieldsModelSerializer):
    """Serializer pour la lecture avec relations"""
    client_id = J_StarlinkClientSerializer(read_only=True)
    user_id = AdminUserSimpleSerializer(read_only=True)
    techniciens_list = serializers.SerializerMethodField()
    nombre_techniciens = serializers.SerializerMethodField()
    
    class Meta:
        model = StarlinkProgrammeMissionTerrain
        fields = '__all__'
        expandable_fields = {
            'client_id': J_StarlinkClientSerializer,
            'user_id': AdminUserSimpleSerializer,
        }
    
    def get_techniciens_list(self, obj):
        """Récupérer la liste des techniciens assignés avec leurs infos complètes"""
        from django.db import connection
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT pmt.survey_technicien_id, pmt.date_assignation,
                       au.admin_id, au.nom, au.prenom, au.email_pro, 
                       au.telephone, au.profil_id, au.fonction_id
                FROM starlink.starlink_programme_mission_terrain_technicien pmt
                LEFT JOIN public.admin_user au 
                    ON pmt.survey_technicien_id = au.admin_id
                WHERE pmt.programme_id = %s
                ORDER BY pmt.date_assignation DESC
                """,
                [obj.id]
            )
            columns = [col[0] for col in cursor.description]
            return [dict(zip(columns, row)) for row in cursor.fetchall()]
    
    def get_nombre_techniciens(self, obj):
        """Compter le nombre de techniciens assignés"""
        from django.db import connection
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT COUNT(*) FROM starlink.starlink_programme_mission_terrain_technicien WHERE programme_id = %s",
                [obj.id]
            )
            return cursor.fetchone()[0]


class I_StarlinkProgrammeMissionTerrainSerializer(serializers.ModelSerializer):
    """Serializer pour la création/modification avec insertion automatique des techniciens"""
    technicien_ids = serializers.ListField(
        child=serializers.IntegerField(),
        write_only=True,
        required=False,
        help_text="Liste des IDs des techniciens à assigner (format JSON: [1, 2, 3])",
        style={'base_template': 'textarea.html'}
    )
    
    class Meta:
        model = StarlinkProgrammeMissionTerrain
        fields = [
            'id', 'client_id', 'user_id', 'date_declaration', 
            'date_intervention', 'heure_intervention', 'type_intervention', 
            'created_at', 'updated_at', 'technicien_ids'
        ]
        extra_kwargs = {
            'id': {'read_only': True},
            'date_declaration': {'read_only': True},
            'created_at': {'read_only': True},
            'updated_at': {'read_only': True},
        }
    
    def validate_technicien_ids(self, value):
        """Valider et parser le champ technicien_ids"""
        # Si c'est une chaîne (depuis l'interface HTML), la parser
        if isinstance(value, str):
            import json
            try:
                value = json.loads(value)
            except json.JSONDecodeError:
                raise serializers.ValidationError(
                    "Format invalide. Utilisez le format JSON: [1, 2, 3]"
                )
        
        # Vérifier que c'est une liste
        if not isinstance(value, list):
            raise serializers.ValidationError(
                "Le champ doit être une liste d'entiers"
            )
        
        # Vérifier que tous les éléments sont des entiers
        for item in value:
            if not isinstance(item, int):
                raise serializers.ValidationError(
                    f"Tous les éléments doivent être des entiers. '{item}' n'est pas valide."
                )
        
        return value
    
    def validate(self, data):
        """Validation personnalisée"""
        if 'date_intervention' in data:
            from django.utils import timezone
            # S'assurer que date_intervention n'est pas dans le passé
            # On ajoute une petite marge de 1 minute pour éviter les problèmes de timing
            now = timezone.now()
            if data['date_intervention'] < now:
                # Ajuster automatiquement à maintenant si c'est très proche (moins de 5 minutes)
                time_diff = (now - data['date_intervention']).total_seconds()
                if time_diff < 300:  # 5 minutes
                    data['date_intervention'] = now
                else:
                    raise serializers.ValidationError({
                        'date_intervention': 'La date d\'intervention ne peut pas être dans le passé.'
                    })
        
        return data
    
    def create(self, validated_data):
        """Création avec insertion automatique des techniciens"""
        technicien_ids = validated_data.pop('technicien_ids', [])
        
        # Créer le programme
        programme = StarlinkProgrammeMissionTerrain.objects.create(**validated_data)
        
        # Assigner les techniciens automatiquement avec SQL brut
        if technicien_ids:
            from django.db import connection
            from gestionUtilisateur.modules.admin_user.models import admin_user_new
            
            with connection.cursor() as cursor:
                for technicien_id in technicien_ids:
                    try:
                        # Vérifier que le technicien (admin_user) existe
                        if admin_user_new.objects.filter(admin_id=technicien_id).exists():
                            # Insertion SQL directe - survey_technicien_id stocke l'admin_id
                            cursor.execute(
                                """
                                INSERT INTO starlink.starlink_programme_mission_terrain_technicien 
                                (programme_id, survey_technicien_id, date_assignation)
                                VALUES (%s, %s, CURRENT_TIMESTAMP)
                                ON CONFLICT (programme_id, survey_technicien_id) DO NOTHING
                                """,
                                [programme.id, technicien_id]
                            )
                            print(f"✓ Technicien {technicien_id} assigné au programme {programme.id}")
                        else:
                            print(f"✗ Technicien {technicien_id} n'existe pas dans admin_user")
                    except Exception as e:
                        print(f"✗ Erreur insertion technicien {technicien_id}: {str(e)}")
        
        return programme
    
    def update(self, instance, validated_data):
        """Mise à jour avec gestion des techniciens"""
        technicien_ids = validated_data.pop('technicien_ids', None)
        
        # Mettre à jour le programme
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        
        # Mettre à jour les techniciens si fournis
        if technicien_ids is not None:
            from django.db import connection
            from gestionUtilisateur.modules.admin_user.models import admin_user_new
            
            with connection.cursor() as cursor:
                # Supprimer les anciennes assignations
                cursor.execute(
                    "DELETE FROM starlink.starlink_programme_mission_terrain_technicien WHERE programme_id = %s",
                    [instance.id]
                )
                
                # Créer les nouvelles assignations
                for technicien_id in technicien_ids:
                    try:
                        if admin_user_new.objects.filter(admin_id=technicien_id).exists():
                            cursor.execute(
                                """
                                INSERT INTO starlink.starlink_programme_mission_terrain_technicien 
                                (programme_id, survey_technicien_id, date_assignation)
                                VALUES (%s, %s, CURRENT_TIMESTAMP)
                                """,
                                [instance.id, technicien_id]
                            )
                    except Exception:
                        pass
        
        return instance
