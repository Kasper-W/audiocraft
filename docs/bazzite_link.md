# Bazzite Link (telefon ↔ komputer, bezprzewodowo)

## Co to daje
`bazzite-link` to narzędzie CLI w Pythonie do bezprzewodowej komunikacji telefonu z komputerem (Bazzite/Linux) przez sieć LAN/Wi‑Fi.

## Funkcje (v1)
- serwer TCP JSON do komunikacji bezprzewodowej,
- parowanie urządzeń z kodem tymczasowym,
- lista sparowanych urządzeń,
- sprawdzanie aktualizacji,
- aktualizacja przez `pip install --upgrade`.

## Instalacja
Po instalacji pakietu dostępna jest komenda:

```bash
bazzite-link --help
```

## Użycie
### 1) Start serwera
```bash
bazzite-link start
```
Domyślnie nasłuchuje na `0.0.0.0:8765`.

### 2) Lista urządzeń
```bash
bazzite-link devices
```

### 3) Aktualizacje
```bash
bazzite-link update-check --metadata-url https://example.com/bazzite-link-updates.json
bazzite-link update-apply --package-name audiocraft
```

## Format update metadata (JSON)
```json
{
  "latest_version": "1.2.0",
  "download_url": "https://example.com/release"
}
```

## Manual smoke test
1. Uruchom serwer: `bazzite-link start`
2. Z innego procesu wyślij ping:
```python
import asyncio
import json

async def main():
    reader, writer = await asyncio.open_connection("127.0.0.1", 8765)
    writer.write((json.dumps({"type":"ping","version":1,"payload":{}}) + "\n").encode())
    await writer.drain()
    print((await reader.readline()).decode())
    writer.close()
    await writer.wait_closed()

asyncio.run(main())
```
3. Oczekiwany wynik: odpowiedź typu `pong`.
