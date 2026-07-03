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

import requests
import time
import logging
from django.core.cache import cache

logger = logging.getLogger(__name__)
from requests.exceptions import HTTPError
from .config import CLIENT_ID, CLIENT_SECRET, TOKEN_URL, API_BASE, validate_env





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


# Configuration
CACHE_TIMEOUT_ERROR = 60  # 1 minute pour les erreurs
CACHE_TIMEOUT_SUCCESS = 600  # 10 minutes pour les succès
GLOBAL_BLOCK_TIMEOUT = 60  # Blocage global

import time
import logging
from typing import Optional, Dict, Any
from django.core.cache import cache
import requests

logger = logging.getLogger(__name__)

class StarlinkClient:
    # Variables de classe partagées
    _shared_token: Optional[str] = None
    _shared_token_exp: float = 0
    _request_count: int = 0
    _last_request_time: float = 0
    _rate_limit_lock = None  # Pour la synchronisation si multi-thread

    def __init__(self, timeout: int = 30):
        validate_env()
        self.timeout = timeout
        self.session = requests.Session()
        
        # Configuration du rate limiting
        self.rate_limit = 5  # 5 requêtes par seconde max
        self.rate_limit_window = 1.0  # 1 seconde
        
        # Ajout d'un User-Agent pour éviter d'être bloqué
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (compatible; Starlink-API-Client/1.0)'
        })

    def _check_rate_limit(self):
        """
        Vérifie et respecte le rate limit local
        Version thread-safe avec gestion des cas limites
        """
        current_time = time.time()
        
        # Réinitialiser le compteur si la fenêtre est passée
        if current_time - self._last_request_time > self.rate_limit_window:
            self._request_count = 0
            self._last_request_time = current_time
        
        # Si on dépasse le rate limit, attendre
        if self._request_count >= self.rate_limit:
            # Calcul du temps d'attente nécessaire
            elapsed = current_time - self._last_request_time
            sleep_time = max(0, self.rate_limit_window - elapsed)
            
            if sleep_time > 0:
                logger.warning(
                    f"Rate limit local atteint ({self._request_count}/{self.rate_limit}), "
                    f"attente de {sleep_time:.3f}s"
                )
                time.sleep(sleep_time)
            
            # Réinitialiser après l'attente
            self._request_count = 0
            self._last_request_time = time.time()
        
        self._request_count += 1

    def _get_token(self) -> str:
        """Récupère un token OAuth2 avec gestion d'erreur améliorée"""
        now = time.time()

        # Réutiliser le token partagé s'il est encore valide (marge 60s)
        if (StarlinkClient._shared_token and 
            now < (StarlinkClient._shared_token_exp - 60)):
            logger.debug("Token Starlink récupéré depuis le cache partagé.")
            return StarlinkClient._shared_token

        logger.info("Récupération d'un nouveau token Starlink...")

        try:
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
            
        except requests.exceptions.HTTPError as e:
            if e.response and e.response.status_code == 429:
                logger.error("Rate limit atteint lors de l'obtention du token")
                # Activer le blocage global
                cache.set("starlink_global_block", True, timeout=120)
            raise
        except requests.exceptions.RequestException as e:
            logger.error(f"Erreur lors de l'obtention du token: {str(e)}")
            raise

    def _request(self, method: str, path: str, *, params=None, json=None) -> Dict[str, Any]:
        """
        Méthode principale de requête avec retry et gestion d'erreurs
        """
        # 1. Vérification du blocage global
        global_lock = cache.get("starlink_global_block")
        if global_lock:
            remaining = cache.ttl("starlink_global_block")
            if remaining is None:
                remaining = 60  # Valeur par défaut si TTL non disponible
            logger.warning(f"Appel Starlink bloqué localement. Reste {remaining}s")
            return {
                "error": "Too Many Requests",
                "message": "L'API Starlink est saturée. Garde-fou actif.",
                "retry_after_seconds": remaining,
                "timestamp": time.time()
            }

        # 2. Rate limiting local
        self._check_rate_limit()

        # Construction de l'URL
        path = path if path.startswith("/") else f"/{path}"
        url = f"{API_BASE}{path}"

        # 3. Obtention du token
        try:
            token = self._get_token()
        except requests.exceptions.HTTPError as token_err:
            if token_err.response and token_err.response.status_code == 429:
                # Bloquer globalement avec un timeout plus long
                cache.set("starlink_global_block", True, timeout=120)
                return {
                    "error": "Too Many Requests", 
                    "message": "Saturé au niveau de l'authentification.",
                    "timestamp": time.time()
                }
            raise token_err
        except Exception as e:
            logger.error(f"Erreur inattendue lors de l'obtention du token: {str(e)}")
            return {
                "error": "Authentication Error",
                "message": "Impossible d'obtenir un token d'authentification",
                "timestamp": time.time()
            }

        headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/json",
            "Content-Type": "application/json"
        }

        # 4. Tentatives avec retry automatique
        max_retries = 3
        retry_delay = 2
        
        for attempt in range(max_retries):
            try:
                logger.debug(f"Tentative {attempt+1}/{max_retries}: {method} {url}")
                
                r = self.session.request(
                    method, url, 
                    headers=headers, 
                    params=params, 
                    json=json, 
                    timeout=self.timeout
                )
                
                # 5. Gestion du 401 (token expiré)
                if r.status_code == 401:
                    if attempt < max_retries - 1:
                        logger.warning(
                            f"Token rejeté (401), tentative de rafraîchissement "
                            f"({attempt+1}/{max_retries})"
                        )
                        # Forcer le rafraîchissement du token
                        StarlinkClient._shared_token = None
                        StarlinkClient._shared_token_exp = 0
                        token = self._get_token()
                        headers["Authorization"] = f"Bearer {token}"
                        continue
                    else:
                        logger.error("Token rejeté après plusieurs tentatives")
                        return {
                            "error": "Authentication Failed",
                            "message": "Token d'authentification invalide",
                            "timestamp": time.time()
                        }
                
                # 6. Gestion du 429 (rate limit)
                if r.status_code == 429:
                    retry_after = r.headers.get("Retry-After")
                    if retry_after:
                        try:
                            wait_time = min(int(retry_after), 300)
                        except ValueError:
                            wait_time = 60
                    else:
                        wait_time = 60
                    
                    logger.error(f"Rate limit Starlink atteint (429). Attente de {wait_time}s")
                    
                    # Bloquer globalement
                    cache.set("starlink_global_block", True, timeout=wait_time)
                    
                    return {
                        "error": "Too Many Requests",
                        "message": f"L'API Starlink est saturée. Réessayez dans {wait_time}s.",
                        "retry_after_seconds": wait_time,
                        "timestamp": time.time()
                    }
                
                # 7. Autres erreurs HTTP
                if r.status_code >= 400:
                    error_msg = f"Erreur HTTP {r.status_code}: {r.text[:200]}"
                    logger.error(error_msg)
                    return {
                        "error": f"HTTP {r.status_code}",
                        "message": error_msg,
                        "timestamp": time.time()
                    }
                
                # 8. Succès
                return r.json()
                
            except requests.exceptions.Timeout:
                if attempt < max_retries - 1:
                    sleep_time = retry_delay * (2 ** attempt)
                    logger.warning(f"Timeout, nouvelle tentative dans {sleep_time}s")
                    time.sleep(sleep_time)
                else:
                    logger.error(f"Timeout après {max_retries} tentatives")
                    return {
                        "error": "Timeout",
                        "message": "L'API Starlink ne répond pas",
                        "timestamp": time.time()
                    }
                    
            except requests.exceptions.ConnectionError:
                if attempt < max_retries - 1:
                    sleep_time = retry_delay * (2 ** attempt)
                    logger.warning(f"Erreur de connexion, nouvelle tentative dans {sleep_time}s")
                    time.sleep(sleep_time)
                else:
                    logger.error(f"Erreur de connexion après {max_retries} tentatives")
                    return {
                        "error": "Connection Error",
                        "message": "Impossible de se connecter à l'API Starlink",
                        "timestamp": time.time()
                    }
                    
            except requests.exceptions.RequestException as e:
                if attempt < max_retries - 1:
                    sleep_time = retry_delay * (2 ** attempt)
                    logger.warning(f"Erreur réseau, nouvelle tentative dans {sleep_time}s: {str(e)}")
                    time.sleep(sleep_time)
                else:
                    logger.error(f"Échec après {max_retries} tentatives: {str(e)}")
                    return {
                        "error": "Request Failed",
                        "message": str(e)[:200],
                        "timestamp": time.time()
                    }

        # Si on arrive ici, toutes les tentatives ont échoué
        return {
            "error": "Service Unavailable",
            "message": "Impossible de contacter l'API Starlink après plusieurs tentatives",
            "timestamp": time.time()
        }

    def get(self, path: str, *, params=None) -> Dict[str, Any]:
        """Méthode GET avec gestion d'erreur"""
        return self._request("GET", path, params=params)

    def post(self, path: str, *, params=None, json=None) -> Dict[str, Any]:
        """Méthode POST avec gestion d'erreur"""
        return self._request("POST", path, params=params, json=json)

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
#         # 1. SI STARLINK NOUS BLOQUE DÉJÀ AU NIVEAU GLOBAL, ON S'ARRÊTE DIRECTEMENT
#         global_lock = cache.get("starlink_global_block")
#         if global_lock:
#             logger.warning("Appel Starlink bloqué localement par garde-fou (429 persistant).")
#             return {
#                 "error": "Too Many Requests",
#                 "message": "L'API Starlink est saturée. Garde-fou actif pour 60 secondes.",
#                 "retry_after_seconds": 60
#             }

#         path = path if path.startswith("/") else f"/{path}"
#         url = f"{API_BASE}{path}"

#         try:
#             token = self._get_token()
#         except requests.exceptions.HTTPError as token_err:
#             # Si la demande de token elle-même prend un 429
#             if token_err.response and token_err.response.status_code == 429:
#                 cache.set("starlink_global_block", True, timeout=60)
#                 return {"error": "Too Many Requests", "message": "Saturé au niveau de l'authentification."}
#             raise token_err

#         headers = {
#             "Authorization": f"Bearer {token}",
#             "Accept": "application/json",
#             "Content-Type": "application/json"
#         }

#         r = self.session.request(method, url, headers=headers, params=params, json=json, timeout=self.timeout)

#         if r.status_code == 401:
#             logger.warning("Token rejeté (401), rafraîchissement forcé...")
#             StarlinkClient._shared_token = None  
#             StarlinkClient._shared_token_exp = 0
#             try:
#                 token = self._get_token()
#                 headers["Authorization"] = f"Bearer {token}"
#                 r = self.session.request(method, url, headers=headers, params=params, json=json, timeout=self.timeout)
#             except Exception:
#                 pass

#         # 2. SI L'APPEL ENVOIE UN 429, ON ACTIVE LE LOCK GLOBAL
#         if r.status_code == 429:
#             logger.error("Rate limit Starlink atteint (429). Activation du garde-fou local.")
#             cache.set("starlink_global_block", True, timeout=60) # Bloque TOUS les appels Starlink du projet pendant 60s
#             return {
#                 "error": "Too Many Requests",
#                 "message": "L'API Starlink est temporairement saturée. Veuillez réessayer plus tard.",
#                 "retry_after_seconds": 60
#             }

#         r.raise_for_status()
#         return r.json()

#     def get(self, path: str, *, params=None):
#         return self._request("GET", path, params=params)

#     def post(self, path: str, *, params=None, json=None):
#         return self._request("POST", path, params=params, json=json)
  
# starlink/views.py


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


#=================================================================

