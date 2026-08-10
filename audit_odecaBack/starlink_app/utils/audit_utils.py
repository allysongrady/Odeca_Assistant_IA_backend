"""
Utilitaires pour le système d'audit logging.
Fonctions helper pour capturer le contexte et sérialiser les données.
"""
from django.forms.models import model_to_dict
from django.db import models
import threading


# Thread-local storage pour stocker le contexte de la requête
_thread_locals = threading.local()


def get_current_request():
    """
    Récupère la requête HTTP courante depuis le thread-local storage.
    """
    return getattr(_thread_locals, 'request', None)


def set_current_request(request):
    """
    Stocke la requête HTTP courante dans le thread-local storage.
    """
    _thread_locals.request = request


def clear_current_request():
    """
    Nettoie la requête HTTP du thread-local storage.
    """
    if hasattr(_thread_locals, 'request'):
        del _thread_locals.request


def get_client_ip(request):
    """
    Extrait l'adresse IP réelle du client.
    Gère les proxies et load balancers (X-Forwarded-For, X-Real-IP).

    Args:
        request: Objet HttpRequest Django

    Returns:
        str: Adresse IP du client
    """
    if not request:
        return None

    # Vérifier les headers de proxy
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        # Prendre la première IP (client réel)
        ip = x_forwarded_for.split(',')[0].strip()
        return ip

    # Vérifier X-Real-IP
    x_real_ip = request.META.get('HTTP_X_REAL_IP')
    if x_real_ip:
        return x_real_ip.strip()

    # Fallback sur REMOTE_ADDR
    return request.META.get('REMOTE_ADDR')


def get_user_agent(request):
    """
    Extrait le User-Agent du client.

    Args:
        request: Objet HttpRequest Django

    Returns:
        str: User-Agent du client
    """
    if not request:
        return None

    return request.META.get('HTTP_USER_AGENT', '')


def get_current_user(request):
    """
    Récupère l'utilisateur authentifié de la requête.

    Args:
        request: Objet HttpRequest Django

    Returns:
        User: Utilisateur authentifié ou None
    """
    if not request:
        return None

    user = getattr(request, 'user', None)
    if user and user.is_authenticated:
        return user
    return None


def serialize_model_instance(instance, exclude_fields=None):
    """
    Convertit une instance de modèle Django en dictionnaire.
    Gère les relations ForeignKey et les champs spéciaux.

    Args:
        instance: Instance du modèle Django
        exclude_fields: Liste des champs à exclure

    Returns:
        dict: Représentation sérialisée de l'instance
    """
    if not instance:
        return None

    exclude_fields = exclude_fields or []

    # Champs à toujours exclure
    default_exclude = ['password', 'token', 'secret']
    exclude_fields.extend(default_exclude)

    try:
        # Utiliser model_to_dict pour la conversion de base
        data = model_to_dict(instance, exclude=exclude_fields)

        # Convertir les valeurs non-sérialisables
        for key, value in data.items():
            # Gérer les dates
            if hasattr(value, 'isoformat'):
                data[key] = value.isoformat()
            # Gérer les fichiers
            elif hasattr(value, 'url'):
                data[key] = value.url
            # Gérer les objets non-sérialisables
            elif not isinstance(value, (str, int, float, bool, list, dict, type(None))):
                data[key] = str(value)

        return data
    except Exception as e:
        # En cas d'erreur, retourner une représentation minimale
        return {
            'id': getattr(instance, 'id', None),
            'pk': getattr(instance, 'pk', None),
            '__str__': str(instance),
            '_error': f"Serialization error: {str(e)}"
        }


def compute_diff(old_values, new_values):
    """
    Calcule les différences entre deux dictionnaires.

    Args:
        old_values: Dictionnaire des anciennes valeurs
        new_values: Dictionnaire des nouvelles valeurs

    Returns:
        dict: Dictionnaire des champs modifiés avec old/new
    """
    if not old_values or not new_values:
        return {}

    changes = {}

    # Vérifier les champs modifiés
    for key in new_values.keys():
        old_val = old_values.get(key)
        new_val = new_values.get(key)

        if old_val != new_val:
            changes[key] = {
                'old': old_val,
                'new': new_val
            }

    # Vérifier les champs supprimés
    for key in old_values.keys():
        if key not in new_values:
            changes[key] = {
                'old': old_values[key],
                'new': None
            }

    return changes


def should_audit_model(model_class):
    """
    Détermine si un modèle doit être audité.

    Args:
        model_class: Classe du modèle Django

    Returns:
        bool: True si le modèle doit être audité
    """
    from django.conf import settings

    # Récupérer la liste des modèles exclus depuis settings
    exclude_models = getattr(settings, 'AUDIT_LOG_EXCLUDE_MODELS', [])

    model_name = model_class.__name__

    # Exclure les modèles système
    system_models = ['Session', 'LogEntry', 'ContentType', 'Permission', 'Group']
    if model_name in system_models:
        return False

    # Exclure le modèle AuditLog lui-même
    if model_name == 'AuditLog':
        return False

    # Exclure les modèles configurés
    if model_name in exclude_models:
        return False

    # Vérifier si le modèle appartient à starlink_app
    app_label = model_class._meta.app_label
    if app_label != 'starlink_app':
        return False

    return True


def get_model_old_values(instance):
    """
    Récupère les valeurs actuelles d'une instance depuis la base de données.
    Utile pour capturer l'état avant modification.

    Args:
        instance: Instance du modèle Django

    Returns:
        dict: Valeurs actuelles de l'instance en base
    """
    if not instance.pk:
        return None

    try:
        # Récupérer l'instance depuis la base
        old_instance = instance.__class__.objects.get(pk=instance.pk)
        return serialize_model_instance(old_instance)
    except instance.__class__.DoesNotExist:
        return None


def sanitize_sensitive_data(data, sensitive_fields=None):
    """
    Anonymise les données sensibles dans un dictionnaire.

    Args:
        data: Dictionnaire à anonymiser
        sensitive_fields: Liste des champs sensibles

    Returns:
        dict: Dictionnaire avec données anonymisées
    """
    if not data:
        return data

    sensitive_fields = sensitive_fields or [
        'password', 'token', 'secret', 'api_key',
        'credit_card', 'ssn', 'pin'
    ]

    sanitized = data.copy()

    for field in sensitive_fields:
        if field in sanitized:
            sanitized[field] = '***REDACTED***'

    return sanitized


def format_audit_message(action, entity_type, entity_id, user=None):
    """
    Formate un message d'audit lisible.

    Args:
        action: Type d'action (CREATE, UPDATE, DELETE, etc.)
        entity_type: Type d'entité
        entity_id: ID de l'entité
        user: Utilisateur ayant effectué l'action

    Returns:
        str: Message formaté
    """
    user_str = user.log_in if hasattr(user, 'log_in') else (str(user) if user else "Système")

    action_verbs = {
        'CREATE': 'a créé',
        'UPDATE': 'a modifié',
        'DELETE': 'a supprimé',
        'LOGIN': 's\'est connecté',
        'LOGOUT': 's\'est déconnecté',
        'VIEW': 'a consulté',
        'EXPORT': 'a exporté',
        'IMPORT': 'a importé',
    }

    verb = action_verbs.get(action, 'a effectué une action sur')

    if entity_type and entity_id:
        return f"{user_str} {verb} {entity_type} #{entity_id}"
    elif action in ['LOGIN', 'LOGOUT']:
        return f"{user_str} {verb}"
    else:
        return f"{user_str} {verb} un objet"
