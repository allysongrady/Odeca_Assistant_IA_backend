"""
Interface d'administration Django pour les logs d'audit.
"""
from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from .models import AuditLog


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    """
    Interface admin pour visualiser les logs d'audit.
    Lecture seule - les logs ne peuvent pas être modifiés ou supprimés via l'admin.
    """

    list_display = [
        'id',
        'colored_action',
        'entity_info',
        'user_info',
        'colored_status',
        'ip_address',
        'created_at_formatted',
    ]

    list_filter = [
        'action',
        'status',
        'entity_type',
        'created_at',
    ]

    search_fields = [
        'username',
        'entity_type',
        'entity_id',
        'message',
        'ip_address',
    ]

    readonly_fields = [
        'id',
        'user_id',
        'username',
        'action',
        'entity_type',
        'entity_id',
        'old_values_formatted',
        'new_values_formatted',
        'changes_formatted',
        'ip_address',
        'user_agent',
        'status',
        'message',
        'created_at',
    ]

    fieldsets = (
        ('Informations de base', {
            'fields': ('id', 'created_at', 'status')
        }),
        ('Utilisateur', {
            'fields': ('user_id', 'username', 'ip_address', 'user_agent')
        }),
        ('Action', {
            'fields': ('action', 'entity_type', 'entity_id', 'message')
        }),
        ('Modifications', {
            'fields': ('old_values_formatted', 'new_values_formatted', 'changes_formatted'),
            'classes': ('collapse',)
        }),
    )

    ordering = ['-created_at']
    date_hierarchy = 'created_at'

    # Désactiver les actions de modification et suppression
    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    # Méthodes personnalisées pour l'affichage

    def colored_action(self, obj):
        """Affiche l'action avec une couleur"""
        colors = {
            'CREATE': '#28a745',  # Vert
            'UPDATE': '#ffc107',  # Jaune
            'DELETE': '#dc3545',  # Rouge
            'LOGIN': '#17a2b8',   # Bleu
            'LOGOUT': '#6c757d',  # Gris
            'VIEW': '#007bff',    # Bleu clair
            'EXPORT': '#6f42c1',  # Violet
            'IMPORT': '#fd7e14',  # Orange
        }
        color = colors.get(obj.action, '#000000')
        return format_html(
            '<span style="color: {}; font-weight: bold;">{}</span>',
            color,
            obj.get_action_display()
        )
    colored_action.short_description = 'Action'

    def colored_status(self, obj):
        """Affiche le statut avec une couleur"""
        colors = {
            'SUCCESS': '#28a745',
            'FAILED': '#dc3545',
            'PENDING': '#ffc107',
        }
        color = colors.get(obj.status, '#000000')
        return format_html(
            '<span style="color: {}; font-weight: bold;">{}</span>',
            color,
            obj.get_status_display()
        )
    colored_status.short_description = 'Statut'

    def entity_info(self, obj):
        """Affiche les informations de l'entité"""
        if obj.entity_type and obj.entity_id:
            return format_html(
                '<strong>{}</strong><br/><small>ID: {}</small>',
                obj.entity_type,
                obj.entity_id
            )
        return '-'
    entity_info.short_description = 'Entité'

    def user_info(self, obj):
        """Affiche les informations de l'utilisateur"""
        if obj.user_id:
            url = reverse('admin:gestionUtilisateur_admin_user_change', args=[obj.user_id.admin_id])
            return format_html(
                '<a href="{}">{}</a>',
                url,
                obj.username or f"User #{obj.user_id.admin_id}"
            )
        elif obj.username:
            return obj.username
        return 'Anonyme'
    user_info.short_description = 'Utilisateur'

    def created_at_formatted(self, obj):
        """Affiche la date formatée"""
        return obj.created_at.strftime('%d/%m/%Y %H:%M:%S')
    created_at_formatted.short_description = 'Date'
    created_at_formatted.admin_order_field = 'created_at'

    def old_values_formatted(self, obj):
        """Affiche les anciennes valeurs formatées"""
        if obj.old_values:
            import json
            return format_html(
                '<pre style="background: #f5f5f5; padding: 10px; border-radius: 5px;">{}</pre>',
                json.dumps(obj.old_values, indent=2, ensure_ascii=False)
            )
        return '-'
    old_values_formatted.short_description = 'Anciennes valeurs'

    def new_values_formatted(self, obj):
        """Affiche les nouvelles valeurs formatées"""
        if obj.new_values:
            import json
            return format_html(
                '<pre style="background: #f5f5f5; padding: 10px; border-radius: 5px;">{}</pre>',
                json.dumps(obj.new_values, indent=2, ensure_ascii=False)
            )
        return '-'
    new_values_formatted.short_description = 'Nouvelles valeurs'

    def changes_formatted(self, obj):
        """Affiche les modifications formatées"""
        changes = obj.get_changes_summary()
        if changes:
            import json
            return format_html(
                '<pre style="background: #fff3cd; padding: 10px; border-radius: 5px;">{}</pre>',
                json.dumps(changes, indent=2, ensure_ascii=False)
            )
        return 'Aucune modification'
    changes_formatted.short_description = 'Résumé des modifications'
