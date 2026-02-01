import time
import requests
from .config import CLIENT_ID, CLIENT_SECRET, TOKEN_URL, API_BASE, validate_env

class StarlinkClient:
    def __init__(self, timeout: int = 30):
        validate_env()
        self.timeout = timeout
        self.session = requests.Session()
        self._token = None
        self._token_exp = 0  # epoch seconds

    def _get_token(self) -> str:
        # Si token encore valide (avec marge), on le réutilise
        now = time.time()
        if self._token and now < (self._token_exp - 30):
            return self._token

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

        self._token = data["access_token"]
        expires_in = int(data.get("expires_in", 900))
        self._token_exp = now + expires_in
        return self._token

    def _request(self, method: str, path: str, *, params=None, json=None):
        path = path if path.startswith("/") else f"/{path}"
        url = f"{API_BASE}{path}"

        token = self._get_token()
        headers = {"Authorization": f"Bearer {token}", "Accept": "application/json"}

        r = self.session.request(
            method,
            url,
            headers=headers,
            params=params,
            json=json,
            timeout=self.timeout,
        )

        # Si token expiré/invalid → refresh une fois
        if r.status_code == 401:
            self._token = None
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
