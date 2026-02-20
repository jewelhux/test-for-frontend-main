from time import time
from functools import lru_cache
from datetime import datetime

from settings import settings

from files.utils.jwt_manager import JwtManager


class JWTCreator:
    def __init__(
        self,
        access_token_expire_time: int,
        refresh_token_expire_time: int,
        username: str,
        manager: JwtManager,
        **kwargs,
    ):
        self._access_token_expire_time = access_token_expire_time
        self._refresh_token_expire_time = refresh_token_expire_time
        self._username = username

        self._manager = manager

        self._additional_claims = kwargs

        self._access_token = None
        self._refresh_token = None

        # set additional that will be added to token

    def _add_additional_claims(self, payload):
        for k, v in self._additional_claims.items():
            if isinstance(v, datetime):
                payload[k] = v.isoformat()
                continue

            payload[k] = v

    def _create_access_token(self) -> bytes:
        timestamp = int(time())

        payload = {
            "sub": self._username,
            "token_type": settings.auth.ACCESS_TOKEN_TYPE or "access",
            "iat": timestamp,
            "exp": timestamp + self._access_token_expire_time,
        }

        self._add_additional_claims(payload=payload)
        return self._manager.encode_jwt(payload=payload)

    def _create_refresh_token(self) -> bytes:
        timestamp = int(time())

        payload = {
            "sub": self._username,
            "token_type": settings.auth.REFRESH_TOKEN_TYPE or "refresh",
            "iat": timestamp,
            "exp": timestamp + self._refresh_token_expire_time,
        }

        self._add_additional_claims(payload=payload)
        return self._manager.encode_jwt(payload)

    @property
    def access_token(self) -> str:
        if self._access_token is None:
            self._access_token = self._create_access_token()
            return self._access_token

        return self._access_token

    @property
    def refresh_token(self) -> str:
        if self._refresh_token is None:
            self._refresh_token = self._create_refresh_token()
            return self._refresh_token

        return self._refresh_token
