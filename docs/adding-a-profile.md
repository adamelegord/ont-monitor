# Menambah Profile

1. Buat `ont_monitor/profiles/<vendor>.py`, subclass `Profile`.
2. `commands` hanya boleh perintah **read-only** (display/show/get).
3. `parse(outputs)` mengembalikan dict dengan kunci `optic`, `pon`, `system`, `wifi_clients`.
4. Tambahkan fixture output yang sudah disanitasi (hapus serial, MAC asli, IP publik) + test parser.
5. Daftarkan di `PROFILES`.
