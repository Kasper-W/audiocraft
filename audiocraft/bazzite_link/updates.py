import json
import subprocess
import urllib.request
from dataclasses import dataclass
from typing import Optional


@dataclass
class UpdateInfo:
    latest_version: str
    download_url: Optional[str] = None


def _normalize_semver(version: str):
    return tuple(int(part) for part in version.split(".") if part.isdigit())


def is_newer_version(current: str, latest: str) -> bool:
    return _normalize_semver(latest) > _normalize_semver(current)


def check_for_updates(current_version: str, metadata_url: str) -> Optional[UpdateInfo]:
    with urllib.request.urlopen(metadata_url, timeout=10) as response:
        payload = json.loads(response.read().decode("utf-8"))
    latest = payload.get("latest_version")
    if not latest:
        return None
    if is_newer_version(current_version, latest):
        return UpdateInfo(latest_version=latest, download_url=payload.get("download_url"))
    return None


def apply_update(package_name: str = "audiocraft") -> int:
    cmd = ["python", "-m", "pip", "install", "--upgrade", package_name]
    result = subprocess.run(cmd, check=False)
    return int(result.returncode)
