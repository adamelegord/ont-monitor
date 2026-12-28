<div align="center">

# 📡 ONT Monitor

### Pantau ONT-mu dari browser — ringan, lokal, read-only.

**Bahasa Indonesia** · [English](README.en.md)

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-dashboard-000000?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Read-only](https://img.shields.io/badge/Telnet-read--only-1F7A5C)](#keamanan--privasi)
[![License: MIT](https://img.shields.io/badge/License-MIT-D4AF37.svg)](LICENSE)

Monitor ONT ringan **read-only** lewat Telnet, dengan dashboard WebUI lokal (Flask).  
Redaman optik, error PON, CPU/RAM, dan perangkat WiFi — dalam satu halaman.

![Dashboard ONT Monitor (mode demo, data palsu)](docs/screenshot-demo.svg)

<sub>Mode demo dengan data palsu — coba tanpa ONT dan tanpa kredensial.</sub>

</div>

> [!WARNING]
> Hanya untuk ONT milikmu sendiri di jaringanmu sendiri. Telnet itu plaintext — pakai hanya di LAN tepercaya, jangan expose dashboard ke internet.

## ✨ Fitur

| | |
|---|---|
| 🟢 **Status ONT** | Online/offline dalam sekali lihat |
| 🔦 **Redaman optik** | Rx/Tx (dBm) dengan indikator warna rentang sehat |
| 🌡️ **Modul optik** | Suhu, tegangan, dan error PON (BIP/dropped) |
| 🧠 **CPU/RAM ONT** | Bila terbaca dari profile |
| 📶 **Perangkat WiFi** | IP, MAC (bisa disensor), SSID, band, dan rate |
| 🔄 **Refresh otomatis** | Bawaan 60 detik + tombol refresh manual |
| 🎭 **Mode demo** | Lihat dashboard tanpa ONT dan tanpa kredensial |
| 🔒 **Read-only mutlak** | Hanya perintah display/show dari profile, tidak ada endpoint perintah bebas |

## 🚀 Coba cepat (mode demo)

```bash
git clone https://github.com/adamelegord/ont-monitor.git && cd ont-monitor
pip install -r requirements.txt
DEMO_MODE=1 python3 app.py
# buka http://127.0.0.1:8080
```

## 🛠️ Instalasi sungguhan

Syarat: Python 3.10+, ONT dengan telnet aktif, akses LAN ke ONT.

```bash
cp .env.example .env   # isi ONT_HOST, ONT_USERNAME, ONT_PASSWORD milikmu
python3 app.py
```

## ⚙️ Konfigurasi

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

## ✅ Model teruji

| Model | Profile | Status |
|---|---|---|
| Huawei HG8145X6-10 | `huawei` | Teruji live dari STB Armbian (login `WAP>` → `su` → `SU_WAP>`, optik/PON/CPU/RAM/perangkat WiFi terbaca) |

Model Huawei lain kemungkinan jalan; field yang tidak terbaca tampil `—`, bukan crash.
Mau tambah vendor/model? Lihat [docs/adding-a-profile.md](docs/adding-a-profile.md).
Telnet mati/login gagal? Lihat [docs/troubleshooting.md](docs/troubleshooting.md).

## 🧭 Cara kerja

```text
Browser ──> Flask ──> Poller (cache + lock, satu sesi telnet)
                         │
                         └──> ONT ──> parser profile ──> JSON /api/status
```
Telnet client pakai socket stdlib sendiri; satu-satunya dependensi Flask.

## 🔐 Keamanan & privasi

- Dashboard bawaan hanya `127.0.0.1`. Kalau diubah ke `0.0.0.0`, tetap hanya untuk LAN tepercaya.
- Kredensial hanya di `.env` lokal (sudah di-`.gitignore`), tidak pernah di-commit.
- MAC perangkat bisa disensor (`MASK_MAC=1`).

## 🗺️ Roadmap

- [ ] Grafik riwayat
- [ ] Notifikasi Telegram
- [ ] Profile ZTE
- [ ] Multi-ONT

## 📄 Lisensi

MIT. Tidak berafiliasi dengan Huawei atau IndiHome/Telkom.
