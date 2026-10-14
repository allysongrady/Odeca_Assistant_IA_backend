"""
Modèle d'audit logging pour tracer toutes les actions dans starlink_app.
Enregistre automatiquement : CREATE, UPDATE, DELETE, LOGIN, LOGOUT
"""
from django.db import models
from django.conf import settings
from django.contrib.auth import get_user_model


def resolve_audit_user(user):
    if user is None:
        return None

    user_model = get_user_model()
    if isinstance(user, user_model):
        return user

    if isinstance(user, models.Model) and user._meta.db_table == user_model._meta.db_table:
        if user.pk is None:
            raise ValueError("Cannot resolve an unsaved audit user.")
        return user_model._default_manager.get(pk=user.pk)

    user_label = user._meta.label if isinstance(user, models.Model) else type(user).__name__
    raise TypeError(
        f"Audit user must be an instance of {user_model._meta.label}; got {user_label}."
    )


class AuditLog(models.Model):
    """
    Table d'audit pour enregistrer toutes les actions effectuées dans l'application.
    Capture : qui, quoi, quand, où, comment et pourquoi.
    """

    ACTION_CHOICES = [
        ('CREATE', 'Création'),
        ('UPDATE', 'Modification'),
        ('DELETE', 'Suppression'),
        ('LOGIN', 'Connexion'),
        ('LOGOUT', 'Déconnexion'),
        ('VIEW', 'Consultation'),
        ('EXPORT', 'Export'),
        ('IMPORT', 'Import'),
    ]

    STATUS_CHOICES = [
        ('SUCCESS', 'Succès'),
        ('FAILED', 'Échec'),
        ('PENDING', 'En attente'),
    ]

    # Identifiant unique
    id = models.BigAutoField(primary_key=True)

    # Qui a fait l'action
    user_id = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        db_column='user_id',
        related_name='audit_logs',
        help_text="Utilisateur ayant effectué l'action"
    )
    username = models.CharField(
        max_length=150,
        blank=True,
        null=True,
        help_text="Nom d'utilisateur (conservé même si user supprimé)"
    )

    # Action réalisée
    action = models.CharField(
        max_length=50,
        choices=ACTION_CHOICES,
        db_index=True,
        help_text="Type d'action effectuée"
    )

    # Objet concerné
    entity_type = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        db_index=True,
        help_text="Type d'entité (nom du modèle)"
    )
    entity_id = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        db_index=True,
        help_text="ID de l'objet concerné"
    )

    # Détails de modification
    old_values = models.JSONField(
        blank=True,
        null=True,
        help_text="Valeurs avant modification (format JSON)"
    )
    new_values = models.JSONField(
        blank=True,
        null=True,
        help_text="Valeurs après modification (format JSON)"
    )

    # Contexte technique
    ip_address = models.CharField(
        max_length=45,
        blank=True,
        null=True,
        help_text="Adresse IP de l'utilisateur (IPv4 ou IPv6)"
    )
    user_agent = models.TextField(
        blank=True,
        null=True,
        help_text="User-Agent du navigateur/client"
    )

    # Statut
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='SUCCESS',
        db_index=True,
        help_text="Statut de l'opération"
    )

    # Message ou erreur
    message = models.TextField(
        blank=True,
        null=True,
        help_text="Message descriptif ou erreur"
    )

    # Date
    created_at = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
        help_text="Date et heure de l'action"
    )

    class Meta:
        db_table = 'starlink_audit_log'
        ordering = ['-created_at']
        verbose_name = 'Log d\'audit'
        verbose_name_plural = 'Logs d\'audit'
        indexes = [
            models.Index(fields=['-created_at']),
            models.Index(fields=['user_id', '-created_at']),
            models.Index(fields=['entity_type', 'entity_id']),
            models.Index(fields=['action', '-created_at']),
            models.Index(fields=['status', '-created_at']),
        ]

    def __str__(self):
        user_display = self.username or f"User #{self.user_id_id}" if self.user_id else "Anonyme"
        action_display = self.get_action_display()
        entity_display = f"{self.entity_type} #{self.entity_id}" if self.entity_type else "N/A"
        return f"{user_display} - {action_display} - {entity_display}"

    def get_changes_summary(self):
        """
        Retourne un résumé des modifications effectuées.
        """
        if not self.old_values or not self.new_values:
            return {}

        changes = {}
        for key in self.new_values.keys():
            old_val = self.old_values.get(key)
            new_val = self.new_values.get(key)
            if old_val != new_val:
                changes[key] = {
                    'old': old_val,
                    'new': new_val
                }
        return changes

    def get_changed_fields(self):
        """
        Retourne la liste des champs modifiés.
        """
        return list(self.get_changes_summary().keys())

    @classmethod
    def log_action(cls, action, entity_type=None, entity_id=None,
                   user=None, username=None, old_values=None, new_values=None,
                   ip_address=None, user_agent=None, status='SUCCESS', message=None):
        """
        Méthode helper pour créer un log d'audit.

        Usage:
            AuditLog.log_action(
                action='CREATE',
                entity_type='StarlinkClient',
                entity_id=123,
                user=request.user,
                new_values={'nom': 'Test', 'email': 'test@example.com'}
            )
        """
        return cls.objects.create(
            action=action,
            entity_type=entity_type,
            entity_id=str(entity_id) if entity_id else None,
            user_id=resolve_audit_user(user),
            username=username or (user.log_in if user else None),
            old_values=old_values,
            new_values=new_values,
            ip_address=ip_address,
            user_agent=user_agent,
            status=status,
            message=message
        )
