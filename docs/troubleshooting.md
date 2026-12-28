# Troubleshooting

- **Connection refused**: telnet ONT nonaktif/dikunci provider. Untuk cek sesekali pakai aplikasi pantau berbasis web; dashboard 24 jam lewat web tidak disarankan (berat, sesi gampang nyangkut).
- **Login gagal**: cek `ONT_USERNAME`/`ONT_PASSWORD` di `.env` — kredensial ONT milikmu sendiri.
- **Field kosong (—)**: format output firmware-mu beda. Buka issue dengan contoh output yang sudah disanitasi (hapus serial/MAC/IP publik).
- Cek telnet aktif dari Termux/terminal: `telnet 192.168.1.1` — muncul prompt login = aktif.
