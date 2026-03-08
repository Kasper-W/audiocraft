import time

from audiocraft.bazzite_link.security import PairingManager


def test_pairing_token_validates():
    pm = PairingManager(token_ttl_seconds=5)
    token = pm.create_token("dev1")
    assert pm.validate("dev1", token.code)


def test_pairing_token_expires():
    pm = PairingManager(token_ttl_seconds=1)
    token = pm.create_token("dev2")
    time.sleep(1.1)
    assert not pm.validate("dev2", token.code)
