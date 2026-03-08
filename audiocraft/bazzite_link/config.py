import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Any


DEFAULT_CONFIG_PATH = Path.home() / ".config" / "bazzite-link" / "config.json"


@dataclass
class LinkConfig:
    host: str = "0.0.0.0"
    port: int = 8765
    protocol_version: int = 1
    devices: Dict[str, Dict[str, Any]] = field(default_factory=dict)


class ConfigStore:
    def __init__(self, path: Path = DEFAULT_CONFIG_PATH):
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def load(self) -> LinkConfig:
        if not self.path.exists():
            return LinkConfig()
        data = json.loads(self.path.read_text(encoding="utf-8"))
        return LinkConfig(
            host=data.get("host", "0.0.0.0"),
            port=int(data.get("port", 8765)),
            protocol_version=int(data.get("protocol_version", 1)),
            devices=data.get("devices", {}),
        )

    def save(self, cfg: LinkConfig) -> None:
        payload = {
            "host": cfg.host,
            "port": cfg.port,
            "protocol_version": cfg.protocol_version,
            "devices": cfg.devices,
        }
        self.path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
