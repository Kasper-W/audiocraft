import asyncio
import json
from dataclasses import asdict
from typing import Dict, Any

from .config import ConfigStore
from .protocol import parse_message, Message, ProtocolError
from .security import PairingManager


class BazziteLinkServer:
    def __init__(self):
        self.config_store = ConfigStore()
        self.config = self.config_store.load()
        self.pairing = PairingManager()

    def _register_device(self, device_id: str, fingerprint: str) -> None:
        self.config.devices[device_id] = {
            "fingerprint": fingerprint,
            "paired": True,
        }
        self.config_store.save(self.config)

    async def handle_payload(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        try:
            message = parse_message(payload)
        except ProtocolError as exc:
            return {"ok": False, "error": str(exc)}

        if message.msg_type == "pair_request":
            device_id = message.payload.get("device_id", "")
            if not device_id:
                return {"ok": False, "error": "device_id is required"}
            token = self.pairing.create_token(device_id)
            return {
                "ok": True,
                "type": "pair_code",
                "payload": asdict(token),
            }

        if message.msg_type == "pair_confirm":
            device_id = message.payload.get("device_id", "")
            code = message.payload.get("code", "")
            fingerprint = message.payload.get("fingerprint", "unknown")
            if not device_id or not code:
                return {"ok": False, "error": "device_id and code are required"}
            if not self.pairing.validate(device_id, code):
                return {"ok": False, "error": "invalid or expired pairing code"}
            self._register_device(device_id, fingerprint)
            return {"ok": True, "type": "pair_success", "payload": {"device_id": device_id}}

        if message.msg_type == "ping":
            return Message(msg_type="pong", payload={"status": "alive"}).to_dict()

        return {"ok": False, "error": f"unsupported message type: {message.msg_type}"}

    async def _tcp_client(self, reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        data = await reader.readline()
        try:
            payload = json.loads(data.decode("utf-8"))
        except json.JSONDecodeError:
            response = {"ok": False, "error": "invalid json"}
        else:
            response = await self.handle_payload(payload)
        writer.write((json.dumps(response) + "\n").encode("utf-8"))
        await writer.drain()
        writer.close()
        await writer.wait_closed()

    async def run(self) -> None:
        server = await asyncio.start_server(self._tcp_client, self.config.host, self.config.port)
        async with server:
            await server.serve_forever()
