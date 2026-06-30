# import time
# import requests
# from .config import CLIENT_ID, CLIENT_SECRET, TOKEN_URL, API_BASE, validate_env


# import time
# import requests
# import logging

# logger = logging.getLogger(__name__)


# class StarlinkClient:
#     # ── Cache partagé entre toutes les instances ──────────────────────────
#     _shared_token: str = None
#     _shared_token_exp: float = 0  # epoch seconds
#     # ─────────────────────────────────────────────────────────────────────

#     def __init__(self, timeout: int = 30):
#         validate_env()
#         self.timeout = timeout
#         self.session = requests.Session()

#     def _get_token(self) -> str:
#         now = time.time()

#         # Réutiliser le token partagé s'il est encore valide (marge 60s)
#         if StarlinkClient._shared_token and now < (StarlinkClient._shared_token_exp - 60):
#             logger.debug("Token Starlink récupéré depuis le cache partagé.")
#             return StarlinkClient._shared_token

#         logger.info("Récupération d'un nouveau token Starlink...")

#         r = self.session.post(
#             TOKEN_URL,
#             auth=(CLIENT_ID, CLIENT_SECRET),
#             data={"grant_type": "client_credentials"},
#             headers={
#                 "Accept": "application/json",
#                 "Content-Type": "application/x-www-form-urlencoded",
#             },
#             timeout=self.timeout,
#         )
#         r.raise_for_status()
#         data = r.json()

#         # Mettre à jour le cache au niveau CLASSE (partagé entre instances)
#         StarlinkClient._shared_token = data["access_token"]
#         expires_in = int(data.get("expires_in", 900))
#         StarlinkClient._shared_token_exp = now + expires_in

#         logger.info(f"Nouveau token obtenu, expire dans {expires_in}s.")
#         return StarlinkClient._shared_token

#     def _request(self, method: str, path: str, *, params=None, json=None):
#         path = path if path.startswith("/") else f"/{path}"
#         url = f"{API_BASE}{path}"

#         token = self._get_token()
#         headers = {"Authorization": f"Bearer {token}", "Accept": "application/json"}

#         r = self.session.request(
#             method,
#             url,
#             headers=headers,
#             params=params,
#             json=json,
#             timeout=self.timeout,
#         )

#         # Token expiré/invalide → forcer le refresh UNE seule fois
#         if r.status_code == 401:
#             logger.warning("Token rejeté (401), rafraîchissement forcé...")
#             StarlinkClient._shared_token = None  # invalider le cache partagé
#             StarlinkClient._shared_token_exp = 0
#             token = self._get_token()
#             headers["Authorization"] = f"Bearer {token}"
#             r = self.session.request(
#                 method,
#                 url,
#                 headers=headers,
#                 params=params,
#                 json=json,
#                 timeout=self.timeout,
#             )

#         r.raise_for_status()
#         return r.json()

#     def get(self, path: str, *, params=None):
#         return self._request("GET", path, params=params)

#     def post(self, path: str, *, params=None, json=None):
#         return self._request("POST", path, params=params, json=json)

#============================================================================
#============================================================================
#============================================================================

import time
import requests
import logging
from .config import CLIENT_ID, CLIENT_SECRET, TOKEN_URL, API_BASE, validate_env

logger = logging.getLogger(__name__)


# class StarlinkClient:
#     # ── Cache partagé entre toutes les instances ──────────────────────────
#     _shared_token: str = None
#     _shared_token_exp: float = 0  # epoch seconds
#     # ─────────────────────────────────────────────────────────────────────

#     def __init__(self, timeout: int = 30):
#         validate_env()
#         self.timeout = timeout
#         self.session = requests.Session()

#     def _get_token(self) -> str:
#         now = time.time()

#         # Réutiliser le token partagé s'il est encore valide (marge 60s)
#         if StarlinkClient._shared_token and now < (StarlinkClient._shared_token_exp - 60):
#             logger.debug("Token Starlink récupéré depuis le cache partagé.")
#             return StarlinkClient._shared_token

#         logger.info("Récupération d'un nouveau token Starlink...")

#         r = self.session.post(
#             TOKEN_URL,
#             auth=(CLIENT_ID, CLIENT_SECRET),
#             data={"grant_type": "client_credentials"},
#             headers={
#                 "Accept": "application/json",
#                 "Content-Type": "application/x-www-form-urlencoded",
#             },
#             timeout=self.timeout,
#         )
#         r.raise_for_status()
#         data = r.json()

#         # Mettre à jour le cache au niveau CLASSE (partagé entre instances)
#         StarlinkClient._shared_token = data["access_token"]
#         expires_in = int(data.get("expires_in", 900))
#         StarlinkClient._shared_token_exp = now + expires_in

#         logger.info(f"Nouveau token obtenu, expire dans {expires_in}s.")
#         return StarlinkClient._shared_token

#     def _request(self, method: str, path: str, *, params=None, json=None):
#         path = path if path.startswith("/") else f"/{path}"
#         url = f"{API_BASE}{path}"

#         token = self._get_token()
#         headers = {
#             "Authorization": f"Bearer {token}",
#             "Accept": "application/json",
#             "Content-Type": "application/json"
#         }

#         r = self.session.request(
#             method,
#             url,
#             headers=headers,
#             params=params,
#             json=json,
#             timeout=self.timeout,
#         )

#         # Token expiré/invalide → forcer le refresh UNE seule fois
#         if r.status_code == 401:
#             logger.warning("Token rejeté (401), rafraîchissement forcé...")
#             StarlinkClient._shared_token = None  # invalider le cache partagé
#             StarlinkClient._shared_token_exp = 0
#             token = self._get_token()
#             headers["Authorization"] = f"Bearer {token}"
#             r = self.session.request(
#                 method,
#                 url,
#                 headers=headers,
#                 params=params,
#                 json=json,
#                 timeout=self.timeout,
#             )

#         r.raise_for_status()
#         return r.json()

#     def get(self, path: str, *, params=None):
#         return self._request("GET", path, params=params)

#     def post(self, path: str, *, params=None, json=None):
#         return self._request("POST", path, params=params, json=json)


import time
import requests
import logging
from requests.exceptions import HTTPError
from .config import CLIENT_ID, CLIENT_SECRET, TOKEN_URL, API_BASE, validate_env

logger = logging.getLogger(__name__)


class StarlinkClient:
    # ── Cache partagé entre toutes les instances ──────────────────────────
    _shared_token: str = None
    _shared_token_exp: float = 0  # epoch seconds
    # ─────────────────────────────────────────────────────────────────────

    def __init__(self, timeout: int = 30):
        validate_env()
        self.timeout = timeout
        self.session = requests.Session()

    def _get_token(self) -> str:
        now = time.time()

        # Réutiliser le token partagé s'il est encore valide (marge 60s)
        if StarlinkClient._shared_token and now < (StarlinkClient._shared_token_exp - 60):
            logger.debug("Token Starlink récupéré depuis le cache partagé.")
            return StarlinkClient._shared_token

        logger.info("Récupération d'un nouveau token Starlink...")

        r = self.session.post(
            TOKEN_URL,
            auth=(CLIENT_ID, CLIENT_SECRET),
            data={"grant_type": "client_credentials"},
            headers={
                "Accept": "application/json",
                "Content-Type": "application/x-www-form-urlencoded",
            },
            timeout=self.timeout,
        )
        r.raise_for_status()
        data = r.json()

        # Mettre à jour le cache au niveau CLASSE (partagé entre instances)
        StarlinkClient._shared_token = data["access_token"]
        expires_in = int(data.get("expires_in", 900))
        StarlinkClient._shared_token_exp = now + expires_in

        logger.info(f"Nouveau token obtenu, expire dans {expires_in}s.")
        return StarlinkClient._shared_token

    # def _request(self, method: str, path: str, *, params=None, json=None):
    #     path = path if path.startswith("/") else f"/{path}"
    #     url = f"{API_BASE}{path}"

    #     token = self._get_token()
    #     headers = {
    #         "Authorization": f"Bearer {token}",
    #         "Accept": "application/json",
    #         "Content-Type": "application/json"
    #     }

    #     r = self.session.request(
    #         method,
    #         url,
    #         headers=headers,
    #         params=params,
    #         json=json,
    #         timeout=self.timeout,
    #     )

    #     # 1. Token expiré/invalide → forcer le refresh UNE seule fois
    #     if r.status_code == 401:
    #         logger.warning("Token rejeté (401), rafraîchissement forcé...")
    #         StarlinkClient._shared_token = None  # invalider le cache partagé
    #         StarlinkClient._shared_token_exp = 0
    #         token = self._get_token()
    #         headers["Authorization"] = f"Bearer {token}"
    #         r = self.session.request(
    #             method,
    #             url,
    #             headers=headers,
    #             params=params,
    #             json=json,
    #             timeout=self.timeout,
    #         )

    #     # 2. Gestion propre du Rate Limiting (Erreur 429) pour éviter de casser l'application
    #     if r.status_code == 429:
    #         logger.error("Rate limit Starlink atteint (429 Too Many Requests).")
    #         retry_after = r.headers.get("Retry-After", "60")
    #         return {
    #             "error": "Too Many Requests",
    #             "message": "L'API Starlink est temporairement saturée. Veuillez réessayer plus tard.",
    #             "retry_after_seconds": int(retry_after) if retry_after.isdigit() else 60
    #         }

    #     # 3. Validation pour les autres statuts d'erreur HTTP (500, 404, 403, etc.)
    #     r.raise_for_status()
    #     return r.json()

    def _request(self, method: str, path: str, *, params=None, json=None):
        # 1. SI STARLINK NOUS BLOQUE DÉJÀ AU NIVEAU GLOBAL, ON S'ARRÊTE DIRECTEMENT
        global_lock = cache.get("starlink_global_block")
        if global_lock:
            logger.warning("Appel Starlink bloqué localement par garde-fou (429 persistant).")
            return {
                "error": "Too Many Requests",
                "message": "L'API Starlink est saturée. Garde-fou actif pour 60 secondes.",
                "retry_after_seconds": 60
            }

        path = path if path.startswith("/") else f"/{path}"
        url = f"{API_BASE}{path}"

        try:
            token = self._get_token()
        except requests.exceptions.HTTPError as token_err:
            # Si la demande de token elle-même prend un 429
            if token_err.response and token_err.response.status_code == 429:
                cache.set("starlink_global_block", True, timeout=60)
                return {"error": "Too Many Requests", "message": "Saturé au niveau de l'authentification."}
            raise token_err

        headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/json",
            "Content-Type": "application/json"
        }

        r = self.session.request(method, url, headers=headers, params=params, json=json, timeout=self.timeout)

        if r.status_code == 401:
            logger.warning("Token rejeté (401), rafraîchissement forcé...")
            StarlinkClient._shared_token = None  
            StarlinkClient._shared_token_exp = 0
            try:
                token = self._get_token()
                headers["Authorization"] = f"Bearer {token}"
                r = self.session.request(method, url, headers=headers, params=params, json=json, timeout=self.timeout)
            except Exception:
                pass

        # 2. SI L'APPEL ENVOIE UN 429, ON ACTIVE LE LOCK GLOBAL
        if r.status_code == 429:
            logger.error("Rate limit Starlink atteint (429). Activation du garde-fou local.")
            cache.set("starlink_global_block", True, timeout=60) # Bloque TOUS les appels Starlink du projet pendant 60s
            return {
                "error": "Too Many Requests",
                "message": "L'API Starlink est temporairement saturée. Veuillez réessayer plus tard.",
                "retry_after_seconds": 60
            }

        r.raise_for_status()
        return r.json()

    def get(self, path: str, *, params=None):
        return self._request("GET", path, params=params)

    def post(self, path: str, *, params=None, json=None):
        return self._request("POST", path, params=params, json=json)
  
# starlink/views.py

import requests
import time
import logging
from django.core.cache import cache

logger = logging.getLogger(__name__)

class StarlinkDirectClient:
    """Client direct pour l'API Starlink"""
    
    _token = None
    _token_expiry = 0
    
    @classmethod
    def get_token(cls):
        """Récupère un token avec cache"""
        now = time.time()
        
        # Cache Django
        cached = cache.get('starlink_token_direct')
        if cached:
            return cached
        
        # Cache mémoire
        if cls._token and cls._token_expiry > now:
            return cls._token
        
        # Nouveau token
        response = requests.post(
            'https://starlink.com/api/auth/connect/token',
            data={
                'client_id': CLIENT_ID,
                'client_secret': CLIENT_SECRET,
                'grant_type': 'client_credentials'
            }
        )
        
        if response.status_code == 200:
            data = response.json()
            token = data['access_token']
            expires_in = int(data.get('expires_in', 900))
            
            cache.set('starlink_token_direct', token, 840)
            cls._token = token
            cls._token_expiry = now + expires_in - 60
            
            return token
        
        return None
    
    @classmethod
    def get_data(cls):
        """Récupère les données"""
        token = cls.get_token()
        if not token:
            raise Exception("Token invalide")
        
        # Essayer /query
        try:
            response = requests.post(
                'https://starlink.com/api/public/v2/telemetry/query',
                json={},  # Payload vide
                headers={'Authorization': f'Bearer {token}'}
            )
            if response.status_code == 200:
                return response.json()
        except:
            pass
        
        # Fallback sur /stream
        response = requests.post(
            'https://starlink.com/api/public/v2/telemetry/stream',
            json={"batchSize": 1000, "maxLingerMs": 15000},
            headers={'Authorization': f'Bearer {token}'}
        )
        response.raise_for_status()
        return response.json()


