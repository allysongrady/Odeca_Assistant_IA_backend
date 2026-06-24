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

    def _request(self, method: str, path: str, *, params=None, json=None):
        path = path if path.startswith("/") else f"/{path}"
        url = f"{API_BASE}{path}"

        token = self._get_token()
        headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/json",
            "Content-Type": "application/json"
        }

        r = self.session.request(
            method,
            url,
            headers=headers,
            params=params,
            json=json,
            timeout=self.timeout,
        )

        # Token expiré/invalide → forcer le refresh UNE seule fois
        if r.status_code == 401:
            logger.warning("Token rejeté (401), rafraîchissement forcé...")
            StarlinkClient._shared_token = None  # invalider le cache partagé
            StarlinkClient._shared_token_exp = 0
            token = self._get_token()
            headers["Authorization"] = f"Bearer {token}"
            r = self.session.request(
                method,
                url,
                headers=headers,
                params=params,
                json=json,
                timeout=self.timeout,
            )

        r.raise_for_status()
        return r.json()

    def get(self, path: str, *, params=None):
        return self._request("GET", path, params=params)

    def post(self, path: str, *, params=None, json=None):
        return self._request("POST", path, params=params, json=json)

  