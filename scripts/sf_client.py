"""sf_client.py - minimal client credentials client with token reuse and backoff."""
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request

class AuthError(Exception):
    pass

class Client:
    def __init__(self, host, key, secret, opener=urllib.request.urlopen):
        self.base = f"https://{host}"
        self._key, self._secret = key, secret
        self._open = opener
        self._token = None

    @classmethod
    def from_env(cls):
        return cls(os.environ["SF_HOST"], os.environ["SF_KEY"], os.environ["SF_SECRET"])

    def _login(self):
        body = urllib.parse.urlencode({
            "grant_type": "client_credentials",
            "client_id": self._key,
            "client_secret": self._secret}).encode()
        try:
            with self._open(urllib.request.Request(
                    f"{self.base}/services/oauth2/token", data=body), timeout=30) as r:
                self._token = json.load(r)["access_token"]
        except urllib.error.HTTPError as e:
            raise AuthError(f"token request refused with status {e.code}") from None

    def get(self, path, attempts=4):
        for n in range(attempts):
            if self._token is None:
                self._login()
            req = urllib.request.Request(
                self.base + path, headers={"Authorization": f"Bearer {self._token}"})
            try:
                with self._open(req, timeout=30) as r:
                    return json.load(r)
            except urllib.error.HTTPError as e:
                if e.code == 401:
                    self._token = None
                elif e.code in (429, 500, 502, 503) and n < attempts - 1:
                    time.sleep(2 ** n)
                else:
                    raise
        raise AuthError("still refused after retries")

    def __repr__(self):
        return f"Client({self.base})"
