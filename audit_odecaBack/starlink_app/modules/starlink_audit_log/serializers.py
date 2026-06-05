"""
Serializers pour l'API d'audit logging.
"""
from rest_framework import serializers
from .models import AuditLog


class AuditLogSerializer(serializers.ModelSerializer):
    """
    Serializer complet pour les logs d'audit.
    Inclut toutes les informations et relations.
    """
    action_display = serializers.CharField(
        source='get_action_display',
        read_only=True
    )
    status_display = serializers.CharField(
        source='get_status_display',
        read_only=True
    )
    changes_summary = serializers.SerializerMethodField()
    changed_fields = serializers.SerializerMethodField()

    # Informations utilisateur expandues
    user_details = serializers.SerializerMethodField()

    class Meta:
        model = AuditLog
        fields = [
            'id',
            'user_id',  # ID de l'utilisateur (ForeignKey)
            'username',
            'user_details',
            'action',
            'action_display',
            'entity_type',
            'entity_id',
            'old_values',
            'new_values',
            'changes_summary',
            'changed_fields',
            'ip_address',
            'user_agent',
            'status',
            'status_display',
            'message',
            'created_at',
        ]
        read_only_fields = fields  # Tous les champs en lecture seule

    def get_changes_summary(self, obj):
        """Retourne le résumé des modifications"""
        return obj.get_changes_summary()

    def get_changed_fields(self, obj):
        """Retourne la liste des champs modifiés"""
        return obj.get_changed_fields()

    def get_user_details(self, obj):
        """Retourne les détails de l'utilisateur si disponible"""
        if obj.user_id:
            return {
                'id': obj.user_id.admin_id,
                'nom': obj.user_id.nom,
                'prenom': obj.user_id.prenom,
                'email': obj.user_id.log_in,
            }
        return None


class AuditLogListSerializer(serializers.ModelSerializer):
    """
    Serializer simplifié pour la liste des logs d'audit.
    Optimisé pour les performances (moins de champs).
    """
    action_display = serializers.CharField(
        source='get_action_display',
        read_only=True
    )
    status_display = serializers.CharField(
        source='get_status_display',
        read_only=True
    )

    class Meta:
        model = AuditLog
        fields = [
            'id',
            'user_id',  # ID de l'utilisateur (ForeignKey)
            'username',
            'action',
            'action_display',
            'entity_type',
            'entity_id',
            'status',
            'status_display',
            'ip_address',
            'created_at',
        ]
        read_only_fields = fields


class AuditLogStatsSerializer(serializers.Serializer):
    """
    Serializer pour les statistiques d'audit.
    """
    total_logs = serializers.IntegerField()
    logs_by_action = serializers.DictField()
    logs_by_status = serializers.DictField()
    logs_by_entity = serializers.DictField()
    logs_by_user = serializers.DictField()
    recent_activities = AuditLogListSerializer(many=True)
    date_range = serializers.DictField()
