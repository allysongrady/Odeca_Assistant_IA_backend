"""
Signals Django pour l'audit automatique des modèles.
Capture automatiquement : CREATE, UPDATE, DELETE sur tous les modèles de starlink_app.
"""
from django.db.models.signals import post_save, pre_delete, post_delete
from django.contrib.auth.signals import user_logged_in, user_logged_out
from django.dispatch import receiver
from django.apps import apps
from django.conf import settings

from starlink_app.utils.audit_utils import (
    get_current_request,
    get_client_ip,
    get_user_agent,
    get_current_user,
    serialize_model_instance,
    should_audit_model,
    get_model_old_values,
    format_audit_message
)


# Cache pour stocker les valeurs avant modification
_pre_save_cache = {}


def get_user_from_context(request, instance):
    """
    Récupère l'utilisateur depuis le contexte de la requête ou depuis l'instance.
    Retourne (user, username, ip_address, user_agent)
    """
    user = None
    username = None
    ip_address = None
    user_agent = None

    if request:
        # Essayer de récupérer depuis audit_context d'abord (plus fiable)
        if hasattr(request, 'audit_context'):
            user = request.audit_context.get('user')
            username = request.audit_context.get('username')
            ip_address = request.audit_context.get('ip_address')
            user_agent = request.audit_context.get('user_agent')
        else:
            # Fallback : récupérer directement
            user = get_current_user(request)
            username = user.log_in if user and hasattr(user, 'log_in') else None
            ip_address = get_client_ip(request)
            user_agent = get_user_agent(request)

    # Si pas de requête HTTP (shell, migration, etc.)
    # Essayer de récupérer l'utilisateur depuis le modèle
    if not user and instance:
        if hasattr(instance, 'user_id') and instance.user_id:
            user_value = instance.user_id
            if hasattr(user_value, 'log_in'):
                user = user_value
                username = user_value.log_in
            else:
                username = str(user_value)
        elif hasattr(instance, 'created_by') and instance.created_by:
            user_value = instance.created_by
            if hasattr(user_value, 'log_in'):
                user = user_value
                username = user_value.log_in
            else:
                username = str(user_value)

    return user, username, ip_address, user_agent


@receiver(post_save)
def log_model_save(sender, instance, created, **kwargs):
    """
    Signal déclenché après la sauvegarde d'un modèle.
    Enregistre les actions CREATE et UPDATE.
    """
    # Vérifier si le modèle doit être audité
    if not should_audit_model(sender):
        return

    # Vérifier si l'audit est activé
    if not getattr(settings, 'AUDIT_LOG_ENABLED', True):
        return

    # Importer ici pour éviter les imports circulaires
    from starlink_app.modules.starlink_audit_log.models import AuditLog, resolve_audit_user

    # Récupérer le contexte de la requête
    request = get_current_request()

    # Déterminer l'action
    action = 'CREATE' if created else 'UPDATE'

    # Sérialiser les nouvelles valeurs
    new_values = serialize_model_instance(instance)

    # Récupérer les anciennes valeurs pour UPDATE
    old_values = None
    if not created:
        # Essayer de récupérer depuis le cache
        cache_key = f"{sender.__name__}_{instance.pk}"
        old_values = _pre_save_cache.pop(cache_key, None)

    # Récupérer les informations utilisateur
    user, username, ip_address, user_agent = get_user_from_context(request, instance)

    # Créer le message d'audit
    message = format_audit_message(action, sender.__name__, instance.pk, user)

    # Créer le log d'audit
    try:
        audit_user = resolve_audit_user(user)
        AuditLog.objects.create(
            action=action,
            entity_type=sender.__name__,
            entity_id=str(instance.pk),
            user_id=audit_user,
            username=username,
            old_values=old_values,
            new_values=new_values,
            ip_address=ip_address,
            user_agent=user_agent,
            status='SUCCESS',
            message=message
        )
    except Exception as e:
        # En cas d'erreur, logger mais ne pas bloquer l'opération
        print(f"Erreur lors de la création du log d'audit: {e}")


@receiver(pre_delete)
def cache_model_before_delete(sender, instance, **kwargs):
    """
    Signal déclenché AVANT la suppression d'un modèle.
    Cache les valeurs pour les enregistrer dans le log.
    """
    # Vérifier si le modèle doit être audité
    if not should_audit_model(sender):
        return

    # Vérifier si l'audit est activé
    if not getattr(settings, 'AUDIT_LOG_ENABLED', True):
        return

    # Sérialiser et cacher les valeurs
    cache_key = f"delete_{sender.__name__}_{instance.pk}"
    _pre_save_cache[cache_key] = serialize_model_instance(instance)


@receiver(post_delete)
def log_model_delete(sender, instance, **kwargs):
    """
    Signal déclenché après la suppression d'un modèle.
    Enregistre l'action DELETE.
    """
    # Vérifier si le modèle doit être audité
    if not should_audit_model(sender):
        return

    # Vérifier si l'audit est activé
    if not getattr(settings, 'AUDIT_LOG_ENABLED', True):
        return

    # Importer ici pour éviter les imports circulaires
    from starlink_app.modules.starlink_audit_log.models import AuditLog, resolve_audit_user

    # Récupérer le contexte de la requête
    request = get_current_request()

    # Récupérer les anciennes valeurs depuis le cache
    cache_key = f"delete_{sender.__name__}_{instance.pk}"
    old_values = _pre_save_cache.pop(cache_key, None)

    # Récupérer les informations utilisateur
    user, username, ip_address, user_agent = get_user_from_context(request, instance)

    # Créer le message d'audit
    message = format_audit_message('DELETE', sender.__name__, instance.pk, user)

    # Créer le log d'audit
    try:
        audit_user = resolve_audit_user(user)
        AuditLog.objects.create(
            action='DELETE',
            entity_type=sender.__name__,
            entity_id=str(instance.pk),
            user_id=audit_user,
            username=username,
            old_values=old_values,
            new_values=None,
            ip_address=ip_address,
            user_agent=user_agent,
            status='SUCCESS',
            message=message
        )
    except Exception as e:
        # En cas d'erreur, logger mais ne pas bloquer l'opération
        print(f"Erreur lors de la création du log d'audit: {e}")


@receiver(user_logged_in)
def log_user_login(sender, request, user, **kwargs):
    """
    Signal déclenché lors de la connexion d'un utilisateur.
    Enregistre l'action LOGIN.
    """
    # Vérifier si l'audit est activé
    if not getattr(settings, 'AUDIT_LOG_ENABLED', True):
        return

    # Importer ici pour éviter les imports circulaires
    from starlink_app.modules.starlink_audit_log.models import AuditLog, resolve_audit_user

    # Récupérer les informations de contexte
    ip_address = get_client_ip(request)
    user_agent = get_user_agent(request)
    username = user.log_in if hasattr(user, 'log_in') else str(user)

    # Créer le message d'audit
    message = f"{username} s'est connecté depuis {ip_address}"

    # Créer le log d'audit
    try:
        audit_user = resolve_audit_user(user)
        AuditLog.objects.create(
            action='LOGIN',
            entity_type='User',
            entity_id=str(user.pk),
            user_id=audit_user,
            username=username,
            old_values=None,
            new_values={'login_time': request.META.get('HTTP_DATE')},
            ip_address=ip_address,
            user_agent=user_agent,
            status='SUCCESS',
            message=message
        )
    except Exception as e:
        print(f"Erreur lors de la création du log de connexion: {e}")


@receiver(user_logged_out)
def log_user_logout(sender, request, user, **kwargs):
    """
    Signal déclenché lors de la déconnexion d'un utilisateur.
    Enregistre l'action LOGOUT.
    """
    # Vérifier si l'audit est activé
    if not getattr(settings, 'AUDIT_LOG_ENABLED', True):
        return

    # Vérifier si l'utilisateur existe (peut être None)
    if not user:
        return

    # Importer ici pour éviter les imports circulaires
    from starlink_app.modules.starlink_audit_log.models import AuditLog, resolve_audit_user

    # Récupérer les informations de contexte
    ip_address = get_client_ip(request)
    user_agent = get_user_agent(request)
    username = user.log_in if hasattr(user, 'log_in') else str(user)

    # Créer le message d'audit
    message = f"{username} s'est déconnecté"

    # Créer le log d'audit
    try:
        audit_user = resolve_audit_user(user)
        AuditLog.objects.create(
            action='LOGOUT',
            entity_type='User',
            entity_id=str(user.pk),
            user_id=audit_user,
            username=username,
            old_values=None,
            new_values={'logout_time': request.META.get('HTTP_DATE')},
            ip_address=ip_address,
            user_agent=user_agent,
            status='SUCCESS',
            message=message
        )
    except Exception as e:
        print(f"Erreur lors de la création du log de déconnexion: {e}")


# Signal personnalisé pour les actions manuelles
def log_custom_action(action, entity_type=None, entity_id=None,
                      old_values=None, new_values=None,
                      message=None, status='SUCCESS'):
    """
    Fonction helper pour logger des actions personnalisées.

    Usage:
        from starlink_app.signals.audit_signals import log_custom_action

        log_custom_action(
            action='EXPORT',
            entity_type='StarlinkClient',
            message='Export de 100 clients en CSV'
        )
    """
    # Vérifier si l'audit est activé
    if not getattr(settings, 'AUDIT_LOG_ENABLED', True):
        return

    # Importer ici pour éviter les imports circulaires
    from starlink_app.modules.starlink_audit_log.models import AuditLog, resolve_audit_user

    # Récupérer le contexte de la requête
    request = get_current_request()

    user, username, ip_address, user_agent = get_user_from_context(request, None)

    # Créer le log d'audit
    try:
        audit_user = resolve_audit_user(user)
        AuditLog.objects.create(
            action=action,
            entity_type=entity_type,
            entity_id=str(entity_id) if entity_id else None,
            user_id=audit_user,
            username=username,
            old_values=old_values,
            new_values=new_values,
            ip_address=ip_address,
            user_agent=user_agent,
            status=status,
            message=message
        )
    except Exception as e:
        print(f"Erreur lors de la création du log d'audit personnalisé: {e}")
