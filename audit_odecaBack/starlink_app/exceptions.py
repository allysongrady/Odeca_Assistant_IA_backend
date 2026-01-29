"""
Exceptions personnalisées pour l'application Starlink
"""


class StarlinkAPIException(Exception):
    """Exception de base pour les erreurs de l'API Starlink"""
    pass


class StarlinkAuthenticationException(StarlinkAPIException):
    """Exception levée lors d'erreurs d'authentification avec l'API Starlink"""
    pass


class StarlinkBillingException(StarlinkAPIException):
    """Exception levée lors d'erreurs de récupération des données de facturation"""
    pass


class StarlinkValidationException(Exception):
    """Exception levée lors d'erreurs de validation des paramètres"""
    pass