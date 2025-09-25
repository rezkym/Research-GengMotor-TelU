# GankMotor — ONVIF Quick Scanner

Sedikit skrip untuk cek layanan ONVIF di kamera IP dan mencoba kombinasi login umum, lalu menampilkan RTSP Stream URI jika berhasil.

**Fitur singkat**
- Cek HTTP endpoint `/onvif/device_service` pada beberapa port.
- Coba login ONVIF dengan daftar user/password sederhana.
- Tampilkan informasi perangkat dan daftar RTSP URI dari profil media.

## Persyaratan
- Python 3.8+ (disarankan 3.10 atau lebih baru)
- macOS/Linux/WSL; Windows juga bisa (sesuaikan aktivasi venv)

## Setup 🛠️
- Masuk ke folder project: `cd /Users/rezky/Documents/Kuliah/Penelitian/GankMotor`
- Buat dan aktifkan virtual environment:
  - Bash/Zsh (macOS/Linux):
    - `python3 -m venv venv`
    - `source venv/bin/activate`
  - PowerShell (Windows):
    - `py -3 -m venv venv`
    - `venv\Scripts\Activate.ps1`
- Upgrade pip (opsional tapi dianjurkan):
  - `pip install --upgrade pip`
- Install dependency utama:
  - `pip install onvif-zeep`

Catatan: paket `onvif-zeep` sudah menyertakan dependensi `zeep` yang dibutuhkan.

Jika ingin mencatat dependensi, Anda bisa membuat file `requirements.txt`:
- `pip freeze > requirements.txt`

## Konfigurasi 🔧
Edit parameter di file `main.py` agar sesuai dengan jaringan/kamera Anda:
- `main.py:6` — `IP` kamera target
- `main.py:7` — daftar `PORTS` untuk dicoba (HTTP layanan ONVIF)
- `main.py:8` — daftar `USERS`
- `main.py:9` — daftar `PASSWORDS`

Contoh cepat (default saat ini):
- IP: `192.168.0.41`
- PORTS: `80, 8000, 8080, 8899, 81`
- USERS: `admin`
- PASSWORDS: kosong, `admin`, `admin123`, `123456`

Tips:
- Tambahkan port lain yang umum untuk kamera Anda jika perlu (mis. 8899, 10080, 5000, 8081).
- Pastikan ONVIF/RTSP diaktifkan di pengaturan kamera.

## Menjalankan 🚀
- Pastikan venv aktif, lalu jalankan:
  - `python main.py`

Output akan menampilkan:
- Status HTTP untuk `http://IP:PORT/onvif/device_service`
- Hasil login ONVIF untuk tiap kombinasi user/password
- Jika berhasil, informasi perangkat dan daftar RTSP URI profil media

Contoh baris sukses:
- `✅ port=80 user=admin pass=(empty)`
- `Device: <Manufacturer> <Model> (FW <Version>)`
- `Profile: <ProfileName> → rtsp://...`

## Keluar dari Virtual Env
- `deactivate`

## Troubleshooting 🧩
- ModuleNotFoundError: `onvif` → jalankan `pip install onvif-zeep` di venv aktif.
- Semua port bernilai `None`/timeout → kamera tidak terjangkau, cek IP, jaringan, atau firewall.
- HTTP `401/403` tetapi tidak login → kredensial salah atau ONVIF dibatasi; coba user/password lain.
- Tidak ada profil/RTSP muncul → aktifkan ONVIF/RTSP di kamera, atau user Anda tidak punya izin media.
- Koneksi lambat/sering timeout → tambah port yang benar, dekatkan jaringan, atau perbesar timeout di `main.py` bila perlu.

## Catatan Keamanan 🔒
- Hanya gunakan pada jaringan/kamera yang Anda miliki atau diizinkan untuk diuji.
- Ganti daftar password default secepatnya setelah berhasil.

## Ringkas Perintah Utama
- Aktifkan venv: `source venv/bin/activate`
- Jalankan: `python main.py`
- Keluar venv: `deactivate`

Selamat mencoba! 😊
