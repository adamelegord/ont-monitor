# ONT Monitor

**English** · [Bahasa Indonesia](README.md)

Lightweight read-only ONT monitor via Telnet with a local Flask dashboard.

> For your own ONT on your own network only. Telnet is plaintext — use it only on a trusted LAN, and do not expose the dashboard to the internet.

![ONT Monitor dashboard (demo mode, fake data)](docs/screenshot-demo.svg)

## Features

- ONT online/offline status
- Optical Rx/Tx power (dBm) with healthy-range colour indicators
- Optical module temperature & voltage, PON errors (BIP/dropped)
- ONT CPU/RAM (when readable)
- WiFi device list: IP, MAC (can be masked), SSID, band, rate
- Automatic refresh (60 seconds by default) + manual refresh button
- **Demo mode** — see the dashboard without an ONT and without credentials
- Strictly read-only: only display/show commands from the profile, no free-form command endpoint

## Quick try (demo mode)

```bash
git clone https://github.com/adamelegord/ont-monitor.git && cd ont-monitor
pip install -r requirements.txt
DEMO_MODE=1 python3 app.py
# open http://127.0.0.1:8080
```

## Real installation

Requirements: Python 3.10+, an ONT with Telnet enabled, LAN access to the ONT.

```bash
cp .env.example .env   # fill in your own ONT_HOST, ONT_USERNAME, ONT_PASSWORD
python3 app.py
```

## Configuration

| Variable | Default | Description |
|---|---|---|
| `DEMO_MODE` | `0` | `1` = fake data, no ONT connection |
| `ONT_HOST` | `192.168.1.1` | ONT IP on the LAN |
| `ONT_PORT` | `23` | Telnet port |
| `ONT_USERNAME` / `ONT_PASSWORD` | empty | Your own ONT credentials |
| `ONT_PROFILE` | `huawei` | Parser profile |
| `POLL_INTERVAL` | `60` | Seconds between polls (min. 15) |
| `BIND_HOST` / `BIND_PORT` | `127.0.0.1` / `8080` | Dashboard address |
| `MASK_MAC` | `1` | Mask half of each device MAC |

## Tested models

| Model | Profile | Status |
|---|---|---|
| Huawei HG8145X6-10 | `huawei` | Tested live from an Armbian STB (login `WAP>` → `su` → `SU_WAP>`, optical/PON/CPU/RAM/WiFi devices readable) |

Other Huawei models will likely work; unreadable fields show `—` instead of crashing.
Want to add a vendor/model? See [docs/adding-a-profile.md](docs/adding-a-profile.md).
Telnet disabled/login failing? See [docs/troubleshooting.md](docs/troubleshooting.md).

## How it works

Browser → Flask → Poller (cache + lock, one Telnet session) → ONT (read-only commands per profile) → parser → JSON `/api/status`.
The Telnet client uses its own stdlib socket; the only dependency is Flask.

## Security & privacy

- The dashboard binds to `127.0.0.1` by default. If you change it to `0.0.0.0`, keep it on a trusted LAN only.
- Credentials live only in your local `.env` (already in `.gitignore`), never committed.
- Device MACs can be masked (`MASK_MAC=1`).

## Roadmap

History graphs · Telegram notifications · ZTE profile · multi-ONT.

## License

MIT. Not affiliated with Huawei or IndiHome/Telkom.
