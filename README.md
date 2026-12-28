# ONT Monitor

Monitor ONT ringan **read-only** lewat Telnet, dengan dashboard WebUI lokal (Flask).
Lightweight read-only ONT monitor via Telnet with a local Flask dashboard.

> Hanya untuk ONT milikmu sendiri di jaringanmu sendiri. Telnet itu plaintext — pakai hanya di LAN tepercaya, jangan expose dashboard ke internet.

![Dashboard ONT Monitor (mode demo, data palsu)](docs/screenshot-demo.svg)

## Fitur

- Status online/offline ONT
- Redaman optik Rx/Tx (dBm) dengan indikator warna rentang sehat
- Suhu & tegangan modul optik, error PON (BIP/dropped)
- CPU/RAM ONT (bila terbaca)
- Daftar perangkat WiFi: IP, MAC (bisa disensor), SSID, band, rate
- Refresh otomatis (bawaan 60 detik) + tombol refresh manual
- **Mode demo** — lihat dashboard tanpa ONT dan tanpa kredensial
- Read-only mutlak: hanya perintah display/show dari profile, tidak ada endpoint perintah bebas

## Coba cepat (mode demo)

```bash
git clone https://github.com/adamelegord/ont-monitor.git && cd ont-monitor
pip install -r requirements.txt
DEMO_MODE=1 python3 app.py
# buka http://127.0.0.1:8080
```

## Instalasi sungguhan

Syarat: Python 3.10+, ONT dengan telnet aktif, akses LAN ke ONT.

```bash
cp .env.example .env   # isi ONT_HOST, ONT_USERNAME, ONT_PASSWORD milikmu
python3 app.py
```

## Konfigurasi

| Variabel | Bawaan | Keterangan |
|---|---|---|
| `DEMO_MODE` | `0` | `1` = data palsu, tanpa koneksi ONT |
| `ONT_HOST` | `192.168.1.1` | IP ONT di LAN |
| `ONT_PORT` | `23` | Port telnet |
| `ONT_USERNAME` / `ONT_PASSWORD` | kosong | Kredensial ONT milikmu sendiri |
| `ONT_PROFILE` | `huawei` | Profile parser |
| `POLL_INTERVAL` | `60` | Detik antar polling (min. 15) |
| `BIND_HOST` / `BIND_PORT` | `127.0.0.1` / `8080` | Alamat dashboard |
| `MASK_MAC` | `1` | Sensor separuh MAC perangkat |

## Model teruji

| Model | Profile | Status |
|---|---|---|
| Huawei HG8145X6-10 | `huawei` | Teruji live dari STB Armbian (login `WAP>` → `su` → `SU_WAP>`, optik/PON/CPU/RAM/perangkat WiFi terbaca) |

Model Huawei lain kemungkinan jalan; field yang tidak terbaca tampil `—`, bukan crash.
Mau tambah vendor/model? Lihat [docs/adding-a-profile.md](docs/adding-a-profile.md).
Telnet mati/login gagal? Lihat [docs/troubleshooting.md](docs/troubleshooting.md).

## Cara kerja

Browser → Flask → Poller (cache + lock, satu sesi telnet) → ONT (perintah read-only per profile) → parser → JSON `/api/status`.
Telnet client pakai socket stdlib sendiri; satu-satunya dependensi Flask.

## Keamanan & privasi

- Dashboard bawaan hanya `127.0.0.1`. Kalau diubah ke `0.0.0.0`, tetap hanya untuk LAN tepercaya.
- Kredensial hanya di `.env` lokal (sudah di-`.gitignore`), tidak pernah di-commit.
- MAC perangkat bisa disensor (`MASK_MAC=1`).

## Roadmap

Grafik riwayat · notifikasi Telegram · profile ZTE · multi-ONT.

## Lisensi

MIT. Tidak berafiliasi dengan Huawei atau IndiHome/Telkom.
