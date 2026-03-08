import argparse
import asyncio
import json
import sys
from pathlib import Path

from audiocraft import __version__

from .config import ConfigStore
from .server import BazziteLinkServer
from .updates import check_for_updates, apply_update


def cmd_start(_args: argparse.Namespace) -> int:
    server = BazziteLinkServer()
    asyncio.run(server.run())
    return 0


def cmd_devices(_args: argparse.Namespace) -> int:
    cfg = ConfigStore().load()
    print(json.dumps(cfg.devices, indent=2))
    return 0


def cmd_update_check(args: argparse.Namespace) -> int:
    info = check_for_updates(__version__, args.metadata_url)
    if info is None:
        print("No updates available.")
        return 0
    print(json.dumps({"latest_version": info.latest_version, "download_url": info.download_url}, indent=2))
    return 0


def cmd_update_apply(args: argparse.Namespace) -> int:
    rc = apply_update(args.package_name)
    print(f"Update command finished with code: {rc}")
    return rc


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="bazzite-link", description="Wireless phone <-> Bazzite link tool")
    sub = parser.add_subparsers(dest="command", required=True)

    p_start = sub.add_parser("start", help="Start wireless link server")
    p_start.set_defaults(func=cmd_start)

    p_devices = sub.add_parser("devices", help="List paired devices")
    p_devices.set_defaults(func=cmd_devices)

    p_uc = sub.add_parser("update-check", help="Check for updates")
    p_uc.add_argument("--metadata-url", required=True, help="URL to update metadata JSON")
    p_uc.set_defaults(func=cmd_update_check)

    p_ua = sub.add_parser("update-apply", help="Apply update using pip")
    p_ua.add_argument("--package-name", default="audiocraft", help="Package to upgrade")
    p_ua.set_defaults(func=cmd_update_apply)

    return parser


def main(argv=None) -> int:
    argv = argv if argv is not None else sys.argv[1:]
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
