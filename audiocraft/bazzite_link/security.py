import secrets
import time
from dataclasses import dataclass
from typing import Dict


@dataclass
class PairingToken:
    code: str
    expires_at: float


class PairingManager:
    def __init__(self, token_ttl_seconds: int = 180):
        self._ttl = token_ttl_seconds
        self._tokens: Dict[str, PairingToken] = {}

    def create_token(self, device_id: str) -> PairingToken:
        code = secrets.token_urlsafe(8)
        token = PairingToken(code=code, expires_at=time.time() + self._ttl)
        self._tokens[device_id] = token
        return token

    def validate(self, device_id: str, code: str) -> bool:
        token = self._tokens.get(device_id)
        if token is None:
            return False
        if time.time() > token.expires_at:
            self._tokens.pop(device_id, None)
            return False
        return secrets.compare_digest(token.code, code)
