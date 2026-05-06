"""
Middleware d'audit pour capturer le contexte des requêtes HTTP.
Stocke automatiquement : IP, User-Agent, User dans le thread-local storage.
UNIQUEMENT pour les requêtes vers starlink_app.
"""
from starlink_app.utils.audit_utils import (
    set_current_request,
    clear_current_request,
    get_client_ip,
    get_user_agent,
    get_current_user
)


class AuditMiddleware:
    """
    Middleware qui capture le contexte des requêtes HTTP pour starlink_app uniquement.
    Permet aux signals et vues d'accéder facilement à ces informations.

    Le middleware ne s'active QUE pour les URLs commençant par /starlink_
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Vérifier si la requête concerne starlink_app
        # On vérifie si l'URL commence par /starlink_
        is_starlink_request = request.path.startswith('/starlink_')

        # Ne capturer le contexte QUE pour les requêtes starlink_app
        if is_starlink_request:
            # Stocker la requête dans le thread-local storage
            set_current_request(request)

            # Ajouter le contexte d'audit à la requête
            request.audit_context = {
                'ip_address': get_client_ip(request),
                'user_agent': get_user_agent(request),
                'user': get_current_user(request),
                'username': get_current_user(request).log_in if get_current_user(request) else None,
            }

        try:
            # Traiter la requête
            response = self.get_response(request)
            return response
        finally:
            # Nettoyer le thread-local storage (seulement si on l'a utilisé)
            if is_starlink_request:
                clear_current_request()

    def process_exception(self, request, exception):
        """
        Appelé en cas d'exception pendant le traitement de la requête.
        Permet de logger les erreurs dans l'audit.
        """
        # Vérifier si c'était une requête starlink
        is_starlink_request = request.path.startswith('/starlink_')

        # Nettoyer le thread-local storage même en cas d'erreur
        if is_starlink_request:
            clear_current_request()

        return None
