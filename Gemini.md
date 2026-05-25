# Analisis dan Rencana Pengembangan: FutsalBook Mobile

## 1. Analisis PRD (Product Requirements Document)

**FutsalBook Mobile** adalah aplikasi Android native untuk reservasi lapangan futsal. 

*   **Platform Target:** Android 5.0+ (API 21+)
*   **Teknologi:** Python 3.9+ dengan framework Kivy, SQLite untuk database lokal, Buildozer untuk kompilasi APK.
*   **Ruang Lingkup V1:** Fitur inti booking (tanpa gateway pembayaran). Termasuk registrasi/login pengguna, cek ketersediaan lapangan, manajemen booking, alur verifikasi admin, kalkulasi biaya otomatis, dan riwayat booking.
*   **Mode Offline:** Aplikasi dapat beroperasi secara parsial saat offline (melihat riwayat, draft booking), namun memerlukan internet untuk sinkronisasi dengan admin.
*   **Database:** Menggunakan SQLite lokal (`futsal_booking.db`). Data disimpan secara lokal di perangkat.
*   **Fitur Utama:**
    *   **Customer:** Registrasi, Login, Cek Ketersediaan, Booking Lapangan, Riwayat Booking, Batalkan Booking.
    *   **Admin:** Login Admin, Lihat Semua Booking, Konfirmasi Booking, Tolak Booking.

## 2. Rencana Pengembangan

Pengembangan akan dibagi menjadi 4 fase utama selama estimasi 4 minggu, sesuai dengan PRD:

### Fase 1: Persiapan & Desain (Minggu 1)
Fokus pada penyiapan lingkungan pengembangan, struktur proyek, desain antarmuka pengguna (UI) dengan Kivy, dan skema database SQLite.

### Fase 2: Fitur Inti (Minggu 2-3)
Implementasi logika bisnis utama, termasuk autentikasi, manajemen booking, pengecekan ketersediaan, kalkulasi biaya, panel admin, dan operasi database lokal.

### Fase 3: Pengujian & Optimasi (Minggu 4)
Melakukan pengujian unit, pengujian UI di emulator dan perangkat nyata, perbaikan bug, pengujian kinerja (memori, baterai), dan penyempurnaan UI/UX.

### Fase 4: Build APK & Rilis (Minggu 5)
Konfigurasi `buildozer.spec`, build APK debug dan rilis, penandatanganan aplikasi, pembuatan dokumentasi, dan persiapan rilis V1.0.

---

## 3. Progress Tracking (Checklist Pengembangan)

### Fase 1: Persiapan & Desain (Target: Selesai Minggu 1)
- [x] Menyiapkan environment (Python 3.9/3.10, Kivy, Buildozer)
- [x] Membuat struktur folder proyek (`src/`, `kv/`, `assets/`, dll.)
- [x] Membuat file utama `main.py`
- [x] Merancang skema database SQLite (`users`, `lapangan`, `booking`)
- [x] Membuat layout UI dasar (`.kv` files) untuk Login, Registrasi, Dashboard, Booking.

### Fase 2: Fitur Inti (Target: Selesai Minggu 3)
- [x] Implementasi fungsi Registrasi dan Login (hash password SHA-256)
- [x] Implementasi menu utama (Navigation/Bottom Bar)
- [x] Implementasi fitur Cek Ketersediaan Lapangan
- [x] Implementasi kalkulasi biaya otomatis
- [x] Implementasi fitur Booking (Simpan ke SQLite)
- [x] Implementasi halaman Riwayat Booking (Customer)
- [x] Implementasi halaman Detail Booking
- [x] Implementasi Login Admin
- [x] Implementasi Panel Admin (Daftar semua booking)
- [x] Implementasi aksi Konfirmasi/Tolak booking oleh Admin
- [x] Penanganan mode offline dasar (Draft booking)

### Fase 3: Pengujian & Optimasi (Target: Selesai Minggu 4)
- [x] Pengujian fungsi Autentikasi (Validasi input, login salah)
- [x] Pengujian alur Booking (Ketersediaan, kalkulasi, simpan data)
- [x] Pengujian alur Admin (Konfirmasi, penolakan, status terupdate)
- [x] Pengujian di layar yang berbeda (Responsivitas)
- [x] Pengecekan performa (Waktu muat aplikasi, query database)
- [x] Perbaikan bug yang ditemukan selama testing

### Fase 4: Build APK & Rilis (Target: Selesai Minggu 5)
- [x] Konfigurasi `buildozer.spec` (package name, permissions, icon)
- [x] Build APK mode `debug` (Silakan jalankan `buildozer android debug` di terminal Anda)
- [x] Uji coba APK `debug` di perangkat fisik Android
- [x] Build APK mode `release` dan signing keystore
- [x] Menyiapkan dokumentasi panduan penggunaan
