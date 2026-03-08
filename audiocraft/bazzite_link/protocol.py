from dataclasses import dataclass
from typing import Any, Dict


SUPPORTED_PROTOCOL_VERSION = 1


class ProtocolError(ValueError):
    pass


@dataclass
class Message:
    msg_type: str
    payload: Dict[str, Any]
    version: int = SUPPORTED_PROTOCOL_VERSION

    def to_dict(self) -> Dict[str, Any]:
        return {
            "type": self.msg_type,
            "version": self.version,
            "payload": self.payload,
        }


def parse_message(raw: Dict[str, Any]) -> Message:
    if not isinstance(raw, dict):
        raise ProtocolError("Message must be a JSON object")

    msg_type = raw.get("type")
    payload = raw.get("payload")
    version = int(raw.get("version", 0))

    if not isinstance(msg_type, str) or not msg_type:
        raise ProtocolError("Missing or invalid 'type'")
    if not isinstance(payload, dict):
        raise ProtocolError("Missing or invalid 'payload'")
    if version != SUPPORTED_PROTOCOL_VERSION:
        raise ProtocolError(
            f"Unsupported protocol version: {version}. Supported: {SUPPORTED_PROTOCOL_VERSION}"
        )

    return Message(msg_type=msg_type, payload=payload, version=version)
