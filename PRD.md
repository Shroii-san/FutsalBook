================================================================================
PRODUCT REQUIREMENTS DOCUMENTATION (PRD) - ANDROID VERSION
FutsalBook Mobile - Aplikasi Booking Lapangan Futsal
================================================================================

Target Platform: Android (APK)
Tanggal Dokumen: 24 April 2026
Departemen: Jurusan Rekayasa Perangkat Lunak (RPL)
Metode Pengembangan: Waterfall
Versi: 1.0 (MVP - Minimum Viable Product)
Status: Ready for Development

================================================================================

1. # EXECUTIVE SUMMARY

FutsalBook Mobile adalah aplikasi Android native untuk reservasi lapangan futsal
yang memudahkan pelanggan melakukan booking kapan saja, di mana saja melalui
smartphone mereka.

Karakteristik V1:

- Platform: Android 5.0+ (API 21+)
- Output: File .apk yang dapat diinstall langsung
- Database: SQLite local storage (tidak ada cloud/server)
- Fitur: Core booking functionality (tanpa payment gateway)
- Tidak memerlukan internet berkelanjutan (offline-capable)
- Single venue / single management

Teknologi:

- Python 3.9+ (dengan Kivy & KivyMD Framework)
- SQLite Database
- Buildozer (untuk build APK)
- Material Design Icons

================================================================================ 2. SCOPE V1 - CORE FEATURES ONLY
================================================================================

INCLUDED dalam V1:
✓ User registration & login
✓ Check lapangan availability
✓ Booking management (create, view, cancel)
✓ Admin verification & approval workflow
✓ Auto cost calculation
✓ Booking history
✓ Simple notifications (local only)
✓ SQLite local database

NOT INCLUDED (untuk v2+):
✗ Payment gateway integration
✗ Online payment processing
✗ Email/SMS notifications (external API)
✗ Cloud backup/sync
✗ Multi-venue support
✗ Customer support chat
✗ Advanced analytics
✗ Web version
✗ API/Web services

================================================================================ 3. ANDROID-SPECIFIC REQUIREMENTS
================================================================================

3.1 TARGET ANDROID DEVICES

Minimum Requirements:

- Android Version: 5.0 (API level 21) and above
- RAM: 256 MB minimum
- Storage: 50 MB free space
- Screen: 4.5" minimum (mobile phone)
- Resolution: 480x800 dp (LDPI) minimum

Recommended:

- Android Version: 8.0+ (API level 26+)
- RAM: 2 GB
- Screen: 5.5" - 6.5"
- Resolution: 1080x1920 (Full HD)

Tested Devices:

- Xiaomi Redmi Note 5 (Android 8.1)
- Samsung A50 (Android 9)
- Oppo A53 (Android 10)
- Realme C3 (Android 11)

  3.2 ANDROID PERMISSIONS REQUIRED

Essential Permissions (AndroidManifest.xml):

- android.permission.INTERNET (for future use)
- android.permission.READ_EXTERNAL_STORAGE (for database backup)
- android.permission.WRITE_EXTERNAL_STORAGE (for database backup)
- android.permission.ACCESS_NETWORK_STATE (for connectivity check)

Optional Permissions (gracefully handled if denied):

- android.permission.CAMERA (future: QR code booking)
- android.permission.ACCESS_FINE_LOCATION (future: venue location)

  3.3 APK BUILD & DISTRIBUTION

APK Output Specifications:

- Filename: FutsalBook-v1.0.apk
- File Size: ~50-70 MB (with all assets)
- Architecture: arm64-v8a, armeabi-v7a (dual support)
- Target SDK: 33 (Android 13)
- Min SDK: 21 (Android 5.0)

Build Process:

1. Python code + Kivy GUI
2. Buildozer compiles to APK
3. Signed with debug/release keystore
4. Final output: FutsalBook-v1.0.apk

Distribution:

- Shared via APK file (manual installation)
- USB transfer to device
- [Future] Google Play Store
- [Future] Alternative app stores

Installation Method:

1. Enable "Unknown Sources" di Settings → Security
2. Copy FutsalBook-v1.0.apk ke device
3. Buka file manager, tap APK
4. Tap "Install"
5. Aplikasi siap digunakan

3.4 LOCAL STORAGE ARCHITECTURE

Database Location:

- Path: /data/data/org.futsalbook.android/databases/futsal_booking.db
- Type: SQLite database file
- Persisted: Setiap close app, data tetap tersimpan
- Backup: Bisa di-backup ke /sdcard/FutsalBook_backup/ (manual)

Local Data Persistence:

- User credentials disimpan local (untuk auto-login)
- Semua booking data disimpan di SQLite
- No cloud sync
- Data hilang jika uninstall app (user perlu backup manual)

Storage Structure:
├── Database: futsal_booking.db
├── App Preferences: shared_preferences.xml
├── Cache: temporary files
└── Backup: /sdcard/FutsalBook_backup/ (if user enables)

3.5 OFFLINE CAPABILITY

What Works Offline:

- Login/authentication (cache credentials locally)
- View past bookings (dari local database)
- View lapangan info (cache data on first load)
- Add new booking (draft → sync when online)
- Settings/preferences

What Requires Internet:

- First time setup (download lapangan data)
- Sync booking with admin
- Check real-time availability (untuk accuracy)
- Receive admin confirmation status updates

Offline Mode Behavior:

- App detects offline → Show "offline mode" banner
- Booking draft disimpan locally
- Saat online lagi → Auto-sync data
- Conflict handling: Last-write-wins (simple strategy)

================================================================================ 4. FUNCTIONAL REQUIREMENTS - ANDROID VERSION
================================================================================

4.1 AUTHENTICATION & ACCOUNT

F-01: REGISTRASI AKUN BARU
Platform: Android mobile app
UI Components:

- EditText: Nama lengkap (required)
- EditText: Username (required, unique)
- EditText: No HP (required, numeric)
- EditText: Password (required, min 6 chars)
- Button: Register
- Link: "Sudah punya akun? Login di sini"

Validation:

- All fields must be filled
- Username must be unique (check local DB)
- Password min 6 characters
- No HP numeric only

Output:

- Success: Account created, redirect to login
- Error: Toast message with specific error

Database:

- INSERT into users table
- Password hashed with SHA-256
- Role default = 'customer'

F-02: LOGIN
UI Components:

- EditText: Username
- EditText: Password (masked)
- Checkbox: "Remember me" (optional)
- Button: Login
- Button: Register (untuk user baru)

Features:

- Validasi username & password
- Remember me = save credential locally (encrypted)
- Auto-login if credential available
- Session stored in SharedPreferences

Output:

- Success: Go to dashboard
- Error: Toast "Username atau password salah"
- Offline: Can login if credential cached

F-03: LOGOUT
Action: User tap logout button
Result: Clear session, redirect to login screen

F-04: AUTO-LOGIN (Optional)
Feature: If "Remember me" was checked
Behavior:

- App detect saved credential
- Auto login on app start
- Show splash screen
- Redirect to dashboard

4.2 BOOKING MANAGEMENT

F-05: CHECK AVAILABILITY (MAIN FEATURE)
Workflow:

1. User tap "Cek Ketersediaan" button
2. Form appears:
   - Spinner: Pilih Lapangan (Lapangan A/B/C)
   - DatePicker: Pilih Tanggal (min: hari ini)
   - TimePicker: Jam Mulai (format: 08:00)
   - TimePicker: Jam Selesai (format: 10:00)
3. Button: "Cek Ketersediaan"

Validation:

- Jam mulai < jam selesai
- Tanggal >= hari ini
- Durasi minimum 1 jam

Process:

- Query local SQLite database
- Check konflik dengan booking existing
- Calculate duration & total cost

Output:

- Status: TERSEDIA / PENUH
- If TERSEDIA:
  - Lapangan: [nama]
  - Jam: [jam_mulai - jam_selesai]
  - Durasi: [X jam]
  - Harga/Jam: Rp [harga]
  - Total Biaya: Rp [total]
  - Button: "BOOKING SEKARANG" (enabled)
- If PENUH:
  - Error message: "Lapangan penuh untuk jam tersebut"
  - Button: "BOOKING SEKARANG" (disabled)

F-06: BOOKING LAPANGAN
Action: User tap "BOOKING SEKARANG" after checking availability

Process:

1. Confirm dialog: "Confirm booking untuk [lapangan] [tanggal] [jam]?"
2. If confirm:
   - Save to local SQLite database
   - Status = 'pending'
   - created_at = current timestamp
   - Show toast: "Booking berhasil! Menunggu verifikasi admin"
3. Redirect to booking history

Database:

- INSERT into booking table
- Fields: user_id, lapangan_id, tanggal, jam_mulai, jam_selesai,
  total_biaya, status='pending', created_at

Offline:

- Booking saved locally first
- Sync ke admin database saat next app start (jika ada koneksi)

F-07: RIWAYAT BOOKING
Screen: "Booking Saya" / "My Bookings"

UI Components:

- RecyclerView: List semua booking user
- CardView per booking showing:
  - Lapangan name (bold, large)
  - Tanggal & waktu (jam_mulai - jam_selesai)
  - Durasi (X jam)
  - Total biaya
  - Status badge (pending/konfirmasi/batal) dengan warna berbeda
    - Pending (orange)
    - Confirmed (green)
    - Cancelled (red)
  - Action buttons: Detail / Batalkan

Features:

- Swipe refresh to reload dari database
- Sort by tanggal (newest first)
- Filter by status (dropdown menu)
- Search by lapangan name (EditText search)

Detail Booking:

- Full screen dengan semua detail
- Harga per jam
- Perhitungan total biaya breakdown
- Button "Batalkan" (if status pending)
- Button "Share booking" (SMS/WA format)

F-08: BATALKAN BOOKING
Condition: Only for bookings with status='pending'

Action: User tap "Batalkan" button di booking card

UI:

- AlertDialog: "Yakin ingin batalkan booking?"
- Two buttons: "Batalkan" / "Batal"

Process:

1. Confirm = delete booking dari local database
2. Status changed to 'batal'
3. Show toast: "Booking berhasil dibatalkan"
4. Refresh list, show cancelled booking (untuk history)

Note:

- Booking yang sudah confirmed tidak bisa dibatalkan
- Hanya admin yang bisa ubah status confirmed ke batal

4.3 ADMIN FEATURES (SEPARATE ADMIN USER)

F-09: ADMIN LOGIN
Special Feature: Admin user (username=admin default)

After login as admin:

- Dashboard shows "ADMIN PANEL" tab
- Different menu options
- Access to all bookings (not just theirs)

F-10: ADMIN - VIEW ALL BOOKINGS
Screen: "Admin Panel" / "Kelola Booking"

UI Components:

- RecyclerView: List semua booking (dari semua customer)
- Filter buttons: Pending / Confirmed / Cancelled
- Sorting: By date, by status, by customer name

Booking Card shows:

- Customer name
- Lapangan
- Tanggal & jam
- Total biaya
- Status badge
- Action buttons: View Detail / Konfirmasi / Tolak

F-11: ADMIN - CONFIRM BOOKING
Action: Admin tap "Konfirmasi" button

Process:

1. AlertDialog: "Konfirmasi booking dari [customer]?"
2. Admin tap "Konfirmasi"
3. Update database: status = 'konfirmasi'
4. Show toast: "Booking berhasil dikonfirmasi"
5. Card disappear from pending list

Effects:

- Status changed to 'konfirmasi'
- Slot lapangan ter-lock
- Customer bisa see confirmed status

F-12: ADMIN - REJECT BOOKING
Action: Admin tap "Tolak" button

Process:

1. Optional: Input reason for rejection
2. AlertDialog: "Tolak booking dari [customer]?"
3. Admin tap "Tolak"
4. Update database: status = 'batal'
5. Reason saved if provided
6. Show toast: "Booking berhasil ditolak"

Effects:

- Status changed to 'batal'
- Slot lapangan menjadi kosong
- Customer dapat rebooking slot yang sama

4.4 LAPANGAN & PRICING

F-13: VIEW DAFTAR LAPANGAN
Screen: "Lapangan" / "Venue Info"

UI Components:

- RecyclerView / CardView: List lapangan
- Per card showing:
  - Nama lapangan
  - Jenis (Indoor/Outdoor)
  - Harga per jam
  - [Optional] Photo/icon

Features:

- View all lapangan available
- Tap untuk lihat detail
- Lapangan yang penuh seluruh hari ditandai "FULLY BOOKED"

F-14: LAPANGAN DETAIL
Screen: Detail view per lapangan

Information:

- Nama lapangan (heading)
- Jenis (indoor/outdoor)
- Harga per jam
- Deskripsi singkat
- Jadwal booking hari ini (preview)
- Button: "Booking Lapangan Ini"

4.5 COST CALCULATION

F-15: AUTO COST CALCULATION
Trigger: Setiap user input jam/durasi berubah

Formula:
Total Biaya = (jam_selesai - jam_mulai) × harga_per_jam

Example:

- Lapangan A: Rp 50,000/jam
- Booking: 08:00 - 10:00 (2 jam)
- Total: 2 × 50,000 = Rp 100,000

Display:

- Show in real-time di form
- Update calculation otomatis saat user ubah jam
- Breakdown: [durasi] jam × Rp [harga/jam] = Rp [total]

================================================================================ 5. NON-FUNCTIONAL REQUIREMENTS - ANDROID SPECIFIC
================================================================================

5.1 SECURITY

Password Security:

- All passwords hashed with SHA-256
- No plaintext storage
- SQLite database tidak encrypted (v1)
  - [Future v2] Add SQLCipher encryption
  - For now: assume device di-trust

Local Storage Security:

- User credentials can be cached locally (if "remember me" enabled)
- Cache stored in SharedPreferences (with encryption recommended)
- Database file permissions: mode 0600 (read/write owner only)

API/Network Security:

- N/A (no API calls in v1)
- [Future] TLS/HTTPS when API added

Permissions:

- Only request essential permissions
- Show permission request dialogs
- Graceful degradation if permission denied

  5.2 PERFORMANCE (MOBILE OPTIMIZED)

Response Time:

- UI response < 1 second (mobile standard)
- Database query < 500ms
- App startup < 3 seconds
- Navigate between screens < 1 second

Memory Usage:

- App RAM usage < 100 MB typical
- Database size < 10 MB (for 6 months data)
- No memory leaks (test with Android Profiler)

Battery Optimization:

- No background services (v1)
- No constant location/GPS tracking
- Minimal database queries
- Aggressive cleaning up unused resources

Storage Usage:

- APK size: 50-70 MB
- Database initial: 1 MB (grows as data added)
- Cache: < 5 MB

Network Optimization:

- No background sync (v1)
- On-demand queries only
- Minimal data transfer

  5.3 USABILITY & UX (MOBILE FIRST)

Design Principles - Mobile:

- Single-hand operation
- Thumb-friendly button placement
- Large touch targets (min 48dp)
- Clear visual hierarchy
- Minimal text, maximum icons
- Dark mode support (Android 10+)

Navigation:

- Bottom navigation bar (4-5 main tabs):
  - Home / Dashboard
  - Cek Ketersediaan
  - Booking Saya
  - Lapangan
  - Account / Settings
  - [Admin Only] Admin Panel
- Hamburger menu untuk additional options
- Back button implemented properly
- No deep nesting (max 2-3 levels)

UI Components - Kivy Mobile:

- Material Design principles
- Buttons: 48dp minimum height
- Spinners/Dropdowns: optimized for touch
- DatePicker & TimePicker: native Android dialogs
- Toast messages: quick feedback
- ProgressBar: loading indicators

Screens:

- Portrait orientation primary
- Landscape rotation supported (optional)
- Responsive layouts (scale untuk different sizes)
- Safe areas respected (notch, status bar)

Typography:

- Heading: 20-24sp
- Body text: 14-16sp
- Caption: 12sp
- All readable (min 12sp, contrast AA)

Colors:

- Primary: Brand color (blue/green)
- Secondary: Accent color
- Neutral: Dark gray, light gray, white
- Semantic: Green (success), Red (error), Orange (warning)
- Status badges: Colored appropriately
- Dark mode: Inverted colors

Target Usability Metrics:

- First time user completes booking: < 2 minutes
- Success rate: > 95%
- Error recovery: < 1 click
- NPS Score (user satisfaction): > 70

  5.4 RELIABILITY & DATA PERSISTENCE

Data Persistence:

- All data saved to SQLite immediately
- No data loss on app crash
- Auto-recovery on app restart
- Database integrity checked on startup

Crash Handling:

- Try-catch for all database operations
- Graceful error messages to user
- Log errors untuk debugging
- App never shows force-close (best effort)

Database Backup:

- [Optional] Manual backup button in settings
- Backup file saved to /sdcard/FutsalBook_backup/
- User can restore from backup
- [Future] Auto-backup feature

Offline/Online Transitions:

- Detect connectivity change
- Show offline indicator
- Handle local-only operations gracefully
- Queue operations when offline, sync when online

  5.5 COMPATIBILITY

Android Version Support:

- Min SDK: 21 (Android 5.0)
- Target SDK: 33 (Android 13)
- Compiled against: Android API 33

Testing Matrix:
┌─────────────────────────────────┐
│ Android Version │ Status │
├─────────────────────────────────┤
│ Android 5.0 (21) │ Minimum │
│ Android 6.0 (23) │ Supported │
│ Android 8.0 (26) │ Supported │
│ Android 10 (29) │ Supported │
│ Android 12 (31) │ Supported │
│ Android 13 (33) │ Target │
└─────────────────────────────────┘

Device Compatibility:

- Phone: Primary target
- Tablet: Supported (responsive layout)
- Screen sizes: 4.5" to 7"
- Architectures: arm64-v8a, armeabi-v7a

Kivy Framework Compatibility:

- Kivy >= 2.1.0
- Python 3.9+ (for Android)
- Buildozer latest version

  5.6 LOCALIZATION (FUTURE CONSIDERATION)

V1: Indonesian only
V2: Support for:

- English
- Tagalog (Philippines)
- Other regional languages

Current: All strings hardcoded in Indonesian

5.7 MAINTENANCE & UPDATES

Version Management:

- Version number: 1.0.0, 1.0.1, 1.1.0 (semantic versioning)
- Changelog tracked in text file
- APK named: FutsalBook-v[version].apk

Update Mechanism (V1):

- Manual: User download new APK and install
- [Future V2] In-app update check
- [Future] Differential updates

Logging & Debugging:

- Debug build: Full logs to console
- Release build: Minimal logs (performance)
- Error logs saved to device storage (optional)
- Users can share logs dari settings

================================================================================ 6. ANDROID DEVELOPMENT SETUP
================================================================================

6.1 DEVELOPMENT ENVIRONMENT

Requirements:

- Operating System: Windows 10+, macOS, or Linux
- Python: 3.9 or 3.10 (not 3.11+, compatibility issue with Kivy)
- Java: JDK 11+ (for building APK)
- Android SDK: API 33+ (for target platform)
- Android NDK: Latest version (for C extensions)

Installation Steps:

1. Install Java JDK:
   Download from: https://www.oracle.com/java/technologies/downloads/
   Or: brew install openjdk@11 (macOS)
   Verify: java -version

2. Install Android SDK & NDK:
   Download Android Studio from https://developer.android.com/studio
   Or manual: Download SDK tools separately
   Set ANDROID_SDK_ROOT environment variable
   Set ANDROID_NDK_ROOT environment variable

3. Install Python 3.10:
   Download from https://www.python.org/
   Ensure "Add Python to PATH" is checked
   Verify: python --version

4. Install Buildozer & Kivy:
   pip install buildozer
   pip install kivy[android]>=2.1.0
   pip install cython>=0.29.20

5. Setup Kivy for Android:
   buildozer android debug
   (This downloads and setup Android build tools)

6. Initialize Buildozer Spec:
   buildozer init
   (Creates buildozer.spec file)

6.2 PROJECT STRUCTURE

FutsalBook-Android/
├── main.py (~800 lines, main app)
├── buildozer.spec (Android build configuration)
├── requirements.txt (Python dependencies)
│ ├── kivy>=2.1.0
│ ├── pyyaml
│ └── pillow
├── README_ANDROID.md (Android setup guide)
├── .buildozer/ (Build artifacts, auto-generated)
├── bin/
│ └── FutsalBook-v1.0.apk (Output APK file)
├── src/
│ ├── models/
│ │ ├── user.py (User class)
│ │ ├── booking.py (Booking class)
│ │ └── lapangan.py (Lapangan class)
│ ├── screens/
│ │ ├── login_screen.py
│ │ ├── booking_screen.py
│ │ ├── history_screen.py
│ │ ├── admin_screen.py
│ │ └── settings_screen.py
│ ├── database/
│ │ └── db_manager.py (SQLite operations)
│ └── utils/
│ ├── security.py (Password hashing)
│ ├── validators.py (Input validation)
│ └── constants.py
├── assets/
│ ├── images/
│ │ ├── logo.png
│ │ ├── icons/
│ │ └── splash.png
│ ├── fonts/
│ │ └── roboto.ttf
│ └── data/
│ └── lapangan_data.json
└── kv/
├── login.kv (Kivy layout files)
├── booking.kv
├── history.kv
├── admin.kv
└── common.kv

6.3 BUILDOZER.SPEC CONFIGURATION

Key Settings untuk Android Build:

[app]
title = FutsalBook
package.name = futsalbook
package.domain = org.futsalbook
version = 1.0.0
requirements = python3,kivy,pillow

[buildozer]
android.api = 33
android.minapi = 21
android.ndk = 25b
android.accept_sdk_license = True
android.arch = arm64-v8a
android.permission = INTERNET,READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE

6.4 BUILDING APK

Build Commands:

1. Debug APK (for testing):
   buildozer android debug
   Output: bin/FutsalBook-v1.0-debug.apk

2. Release APK (for distribution):
   buildozer android release
   (Requires keystore setup)
   Output: bin/FutsalBook-v1.0-release.apk

3. Full clean rebuild:
   buildozer android clean
   buildozer android debug

Build Time: 5-15 minutes depending on system

APK Output Location:
After successful build, APK file will be in:
/bin/FutsalBook-v1.0.apk

File Size: 50-70 MB (typical)

6.5 TESTING BEFORE BUILD

Emulator Testing:

- Android emulator from Android Studio (slower)
- Genymotion emulator (faster alternative)
- Set API level 21-33 untuk test range

Device Testing:

- Connect Android device via USB
- Enable USB debugging (Settings → Developer Options)
- Install via: adb install bin/FutsalBook-v1.0-debug.apk
- Test on actual hardware sebelum release

Testing Checklist:
□ All login scenarios (valid/invalid credentials)
□ Booking create & view
□ Check availability accuracy
□ Cost calculation correct
□ Admin confirm/reject workflow
□ Cancel booking functionality
□ Database persistence (uninstall/reinstall test)
□ Offline mode basic operations
□ UI responsive across screen sizes
□ No crashes during normal usage
□ Battery usage reasonable
□ Memory leaks check (Android Profiler)
□ Permission requests work correctly

================================================================================ 7. DATABASE SCHEMA (LOCAL SQLITE)
================================================================================

TABEL: users
┌──────────────────────────────────────┐
│ id │ INTEGER PK │
│ username │ TEXT UNIQUE │
│ password │ TEXT (SHA-256) │
│ nama_lengkap │ TEXT │
│ no_hp │ TEXT │
│ role │ TEXT (customer/adm)│
│ created_at │ TEXT (timestamp) │
│ last_login │ TEXT (timestamp) │
└──────────────────────────────────────┘

TABEL: lapangan
┌──────────────────────────────────────┐
│ id │ INTEGER PK │
│ nama │ TEXT │
│ jenis │ TEXT (Indoor/Out) │
│ harga_perjam │ INTEGER (Rupiah) │
│ is_active │ INTEGER (0/1) │
│ created_at │ TEXT │
└──────────────────────────────────────┘

TABEL: booking
┌──────────────────────────────────────┐
│ id │ INTEGER PK │
│ user_id │ INTEGER FK │
│ lapangan_id │ INTEGER FK │
│ tanggal │ TEXT (YYYY-MM-DD) │
│ jam_mulai │ TEXT (HH:MM) │
│ jam_selesai │ TEXT (HH:MM) │
│ durasi_jam │ INTEGER │
│ harga_perjam │ INTEGER │
│ total_biaya │ INTEGER (Rupiah) │
│ status │ TEXT (pending/konf)│
│ catatan │ TEXT (optional) │
│ created_at │ TEXT (timestamp) │
│ updated_at │ TEXT (timestamp) │
└──────────────────────────────────────┘

Sample Data Initialization:

-- Admin User
INSERT INTO users VALUES
(1, 'admin', [SHA256('admin123')], 'Admin Panel', '0812345678', 'admin', '2026-04-24', NULL)

-- Default Lapangan
INSERT INTO lapangan VALUES
(1, 'Lapangan A', 'Indoor', 50000, 1, '2026-04-24'),
(2, 'Lapangan B', 'Outdoor', 40000, 1, '2026-04-24'),
(3, 'Lapangan C', 'Indoor', 55000, 1, '2026-04-24')

================================================================================ 8. TESTING PLAN - ANDROID
================================================================================

8.1 TEST TYPES

Unit Testing:

- Test business logic (calculation, validation)
- Test database operations (CRUD)
- Test authentication logic
- Tools: pytest, unittest

Integration Testing:

- Test UI + database interaction
- Test complete booking flow
- Test admin approval workflow
- Manual testing on emulator

System Testing (E2E):

- Test entire application workflows
- Test on real devices
- Test edge cases & error handling

UAT (User Acceptance Testing):

- Test with actual users
- Gather feedback
- Fix UX issues

  8.2 TEST CASES CHECKLIST

Authentication:
□ T-01: Valid login credentials → succeed
□ T-02: Invalid password → error message
□ T-03: Empty username → validation error
□ T-04: Register new account → success
□ T-05: Duplicate username registration → error
□ T-06: Password < 6 chars → validation error
□ T-07: Auto-login with saved credential
□ T-08: Logout clears session

Availability Check:
□ T-09: Available slot returns status TERSEDIA
□ T-10: Occupied slot returns status PENUH
□ T-11: Jam mulai > jam selesai → validation error
□ T-12: Past date selection → validation error
□ T-13: Duration < 1 hour → validation error
□ T-14: Cost calculation accuracy

Booking:
□ T-15: Create new booking → success, status pending
□ T-16: Booking conflicting time → error
□ T-17: View booking history → correct list
□ T-18: Cancel pending booking → success
□ T-19: Cannot cancel confirmed booking
□ T-20: Booking persist after app close/reopen

Admin:
□ T-21: Admin login → show admin panel
□ T-22: View all bookings in admin panel
□ T-23: Confirm pending booking → status changed
□ T-24: Reject booking → status changed
□ T-25: Filter bookings by status

UI & Usability:
□ T-26: Navigation buttons work correctly
□ T-27: UI responsive on different screen sizes
□ T-28: Text readable & buttons touchable
□ T-29: No UI overlaps or glitches
□ T-30: Back button behavior correct

Performance:
□ T-31: App startup < 3 seconds
□ T-32: Database query < 500ms
□ T-33: Screen transition smooth
□ T-34: No lag during booking input
□ T-35: No memory leaks (30 min usage test)

Device Compatibility:
□ T-36: Test on Android 5.0 device
□ T-37: Test on Android 10+ device
□ T-38: Test on 4.5" screen
□ T-39: Test on 6.5" screen
□ T-40: Test on tablet (landscape)

Offline Mode:
□ T-41: View past bookings offline
□ T-42: Draft booking offline → sync online
□ T-43: Offline indicator shows

Data Persistence:
□ T-44: Uninstall & reinstall → previous data gone
□ T-45: Manual backup & restore works
□ T-46: Database file encrypted permissions set

Permissions:
□ T-47: Request permissions on first run
□ T-48: Graceful handling if permission denied
□ T-49: App function with minimal permissions

8.3 TESTING DEVICES

Priority Testing:

1. Samsung A50 (Android 9, 6.4", high common)
2. Xiaomi Redmi Note 5 (Android 8, 5.99", mid-range)
3. Android emulator (API 21, 26, 33)

Additional if possible: 4. Realme device (Android 10+) 5. Oppo device (Android 9+) 6. Tablet (if available)

8.4 TEST RESULT DOCUMENTATION

Test Report Template:

- Device: [name, Android version, screen size]
- Test Date: [date]
- Tester: [name]
- APK Version: [1.0.0]
- Overall Status: PASS / FAIL / BLOCKED
- Passed: [X/Y]
- Failed: [X]
- Issues Found: [list with severity]
- Screenshots/Logs: [attach if any crash]

================================================================================ 9. ANDROID-SPECIFIC CONSIDERATIONS
================================================================================

9.1 KIVY MOBILE QUIRKS & SOLUTIONS

Back Button Handling:

```
Use: App.get_running_app().stop() for proper exit
Handle back button to avoid accidental close
Implement back stack navigation properly
```

Storage Path Access:

```
Android 10+: Scoped storage restrictions
Use: Android app-specific directory
Path: /data/data/[package.name]/databases/
Don't rely on /sdcard/ for primary data
```

Permissions Runtime:

```
Android 6.0+ requires runtime permission requests
Check permission before file operations
Show rationale dialog before requesting
Handle permission denials gracefully
```

Screen Rotation:

```
Support both portrait and landscape
Use adaptive layouts
Test orientation changes
Save app state during rotation
```

Keyboard:

```
VirtualKeyboard behavior on Android
Adjust layout when keyboard appears
Hide keyboard after input field loses focus
Test on different keyboard types
```

Kivy Garden Modules:

```
Limited garden modules support on Android
Use only stable, tested modules
Navigation/Mapview might have issues
Consider monkeypatch if needed
```

9.2 ANDROID-SPECIFIC TESTING

Connectivity Tests:

- Disable WiFi → test offline mode
- Turn on WiFi → test sync
- Toggle airplane mode → test transitions
- Poor signal conditions → test behavior

Permission Tests:

- Deny storage permission → test graceful fallback
- Revoke permissions via Settings → app stability
- Re-request after deny → user experience

Lifecycle Tests:

- Pause/resume app repeatedly
- Put app in background, switch apps, return
- Receive notification while in app
- Low battery/memory warning handling

Battery & Thermal Tests:

- Continuous use for 30 minutes
- Monitor CPU usage
- Check battery drain rate
- Monitor thermals (device temperature)

Background/Foreground:

- App properly pauses expensive operations
- No data corruption on sudden exit
- Memory released properly on pause
- Proper resumption of operations

  9.3 DEPLOYMENT & DISTRIBUTION

Release Process:

1. Increment version in buildozer.spec (1.0.0 → 1.0.1, etc)
2. Update CHANGELOG.md
3. Clean build: buildozer android clean
4. Release build: buildozer android release
5. Sign APK with release keystore
6. Test release APK on multiple devices
7. Rename to FutsalBook-v[version].apk
8. Create SHA256 checksum: sha256sum FutsalBook-v1.0.apk

Distribution Methods (V1):

- Direct APK file sharing (USB, cloud)
- Email or messaging apps
- Cloud storage (Google Drive, etc)
- File transfer services
- [Future] Google Play Store

Installation Instructions:

1. Download FutsalBook-v1.0.apk
2. Enable Unknown Sources (Settings → Security)
3. Open file manager, tap APK file
4. Tap "Install"
5. Launch from app drawer
6. First time: Grant permissions + setup

Uninstall:

- Regular: Settings → Apps → FutsalBook → Uninstall
- Complete removal: Also delete app data in Settings

APK Versioning:

- v1.0.0: Initial release
- v1.0.1, v1.0.2: Bug fixes
- v1.1.0: Minor features
- v2.0.0: Major features

================================================================================ 10. DEVELOPMENT TIMELINE - ANDROID BUILD
================================================================================

PHASE 1: SETUP & DESIGN (Week 1)
├─ Setup development environment
├─ Install Android SDK, NDK, Buildozer
├─ Create Kivy project structure
├─ Design UI layouts (Kivy .kv files)
├─ Create database schema for Android
└─ Estimated: 5 days

PHASE 2: CORE FEATURES (Week 2-3)
├─ Implement authentication (login/register)
├─ Build booking management screens
├─ Implement availability check logic
├─ Cost calculation module
├─ Booking history view
├─ Admin panel features
├─ Database operations & queries
├─ Local storage persistence
└─ Estimated: 10 days

PHASE 3: TESTING & OPTIMIZATION (Week 4)
├─ Unit testing (business logic)
├─ UI testing on emulator
├─ Device testing (real hardware)
├─ Bug fixes & optimization
├─ Performance testing (battery, memory)
├─ Security review
├─ Code cleanup & documentation
└─ Estimated: 7 days

PHASE 4: APK BUILD & RELEASE (Week 5)
├─ Configure buildozer.spec properly
├─ Build debug APK, test on devices
├─ Fix any build issues
├─ Create release APK with signing
├─ Final testing on multiple devices
├─ Create documentation & user guide
├─ Prepare distribution package
└─ Estimated: 5 days

TOTAL: 4 weeks (28 days) development time

Key Milestones:

- Day 7: Environment setup complete, UI design finalized
- Day 14: Core features working on emulator
- Day 21: All features tested, major bugs fixed
- Day 28: Release APK ready for distribution

Critical Path:

- Week 1: Setup is blocking everything else
- Week 2: Core features foundation
- Week 3: Admin features completion
- Week 4: Testing & APK building

================================================================================ 11. CONSTRAINTS & ASSUMPTIONS - ANDROID V1
================================================================================

11.1 TECHNICAL CONSTRAINTS

Database:

- SQLite local only (no PostgreSQL, no cloud)
- Max database size: ~20 MB (sufficient for v1)
- No encryption (consider for v2)
- Single app instance only

Networking:

- No API backend (all local)
- No cloud sync
- No real-time updates
- Offline-first architecture

Platform:

- Android only (no iOS, Windows, web)
- Minimum Android 5.0 (API 21)
- No Android wear, TV, or automotive
- Phone-primary (tablet supported but not optimized)

Architecture:

- Single-process app
- No service/background processes
- All operations synchronous (blocking UI on heavy tasks)
- No threading/async on first version

Build & Distribution:

- APK signing with debug key (for testing)
- Release APK requires manual signing
- Manual distribution (no auto-update)
- No version management infrastructure

  11.2 BUSINESS/SCOPE CONSTRAINTS

Features:

- No payment processing
- No SMS/Email integration
- No call/chat support
- No analytics/reporting
- No multi-language support
- Single venue only

Admin:

- Manual verification of all bookings
- No automated approval system
- No bulk operations
- No reports/exports

User Management:

- No password reset via email
- No two-factor authentication
- No social login
- No account recovery mechanism
- No user roles beyond customer/admin

Data:

- No booking history export
- No receipt generation
- No invoices
- No promotional codes
- No cancellation refunds

  11.3 ASSUMPTIONS

Users:

- Android device ownership (smartphone)
- Basic smartphone usage knowledge
- Able to install APK from file
- Internet available at first launch (to sync)
- Willing to grant basic permissions

Device:

- Device time/date set correctly (for booking dates)
- Sufficient storage (100 MB free)
- Minimum RAM 256 MB available
- Not running too many background apps

Data:

- < 100 bookings per lapangan per week
- < 500 total active users
- Database fits entirely in memory when needed
- Backup responsibility on user (if desired)

Deployment:

- Manual distribution of APK files
- Users comfortable downloading APK
- No automatic update mechanism expected
- Testing happens on limited devices

Admin:

- Admin always uses same device for verifications
- Admin checks app frequently (not delayed)
- No concurrent admin users
- Offline admin actions not supported

  11.4 KNOWN LIMITATIONS

Offline:

- Cannot verify real-time availability offline
- Bookings draft locally, sync when online
- Potential conflict if offline too long
- No conflict resolution strategy

Scalability:

- SQLite not suitable for 1000+ users
- No database indexing optimization (v1)
- No caching strategy
- Limited concurrent access

Reliability:

- No automatic backup
- No redundancy
- Data loss if device stolen/lost
- No crash reporting

Security:

- No encryption at rest (database)
- No encryption in transit (no API anyway)
- Credentials cached locally (if remember me)
- Admin no two-factor auth

UX:

- No push notifications
- No booking reminders
- Limited error messages
- Basic UI (not heavily designed)

================================================================================ 12. FUTURE ROADMAP (V2 & BEYOND)
================================================================================

V1.1 (Post-Release Fixes):

- Critical bug fixes
- Performance optimizations
- UI/UX improvements based on feedback
- Additional device testing

V1.5 (Minor Enhancements):

- Multiple lapangan per venue
- Booking reschedule feature
- Simple reporting for admin
- Dark mode support
- Indonesian haptics feedback

V2.0 (Major Upgrade):
├─ Payment Gateway Integration:
│ └─ Midtrans, GCash, or local payment provider
├─ Backend API:
│ └─ Replace local SQLite with API sync
├─ Push Notifications:
│ └─ Booking confirmations, reminders
├─ SMS Notifications:
│ └─ Integration with SMS provider
├─ Email Notifications:
│ └─ Booking details, confirmations
├─ Advanced Booking:
│ └─ Recurring bookings, blackout dates
├─ Customer Support:
│ └─ In-app messaging, tickets
├─ Analytics:
│ └─ Usage statistics, revenue reports
└─ Multi-Venue:
└─ Support multiple locations

V3.0 (Enterprise):

- Web admin dashboard
- Real-time analytics
- Membership/loyalty program
- QR code booking/check-in
- Integration with POS systems
- Multi-language support
- iOS app release
- Advanced reporting & BI

================================================================================ 13. ANDROID PERFORMANCE TARGETS
================================================================================

App Metrics Target:
┌──────────────────────────────────┐
│ Metric │ Target │
├──────────────────────────────────┤
│ App startup time │ < 3 sec │
│ Screen transition │ < 500 ms │
│ Database query │ < 500 ms │
│ Memory usage │ < 100 MB │
│ Battery drain │ < 5% / hour│
│ APK size │ 50-70 MB │
│ Crash rate │ < 0.1% │
│ ANR (freeze) rate │ 0% │
└──────────────────────────────────┘

Profiling Tools:

- Android Profiler (memory, CPU, network)
- Battery Historian (battery consumption)
- Layout Inspector (UI layers)
- Frame Profiler (jank detection)

Success Criteria:

- Smooth 60 FPS on navigation
- No jank (frame drops) on scrolling
- Responsive UI touch feedback (< 100ms)
- No memory leaks after extended use
- Battery drain acceptable (< 5% per hour typical use)

================================================================================ 14. APPROVAL & DEPLOYMENT
================================================================================

Development Team Approval:

Development Lead:
Nama: ******\_\_\_\_****** Tanggal: ****\_\_**** Signature: ****\_\_****

QA Lead:
Nama: ******\_\_\_\_****** Tanggal: ****\_\_**** Signature: ****\_\_****

Project Manager:
Nama: ******\_\_\_\_****** Tanggal: ****\_\_**** Signature: ****\_\_****

Deployment Checklist Before Release:

□ All 40 test cases passed
□ Tested on 3+ different devices
□ No critical bugs remaining
□ APK builds successfully
□ APK size optimized
□ No console errors in debug build
□ Android permissions reviewed
□ Security review completed
□ Documentation complete
□ User manual written
□ Admin guide written
□ Installation guide created
□ Changelog updated
□ Version number updated
□ APK signed with release keystone
□ APK tested on release build
□ Final device testing passed

Ready for Release Approval: □ YES □ NO

Approver: ******\_\_\_\_****** Tanggal: ****\_\_**** Signature: ****\_\_****

================================================================================ 15. SUPPORT & MAINTENANCE (V1)
================================================================================

Support Level:

- V1 = Community support (school/SMK level)
- No dedicated support team
- Documentation primary support method
- Bug reports via GitHub/email

Known Issues Log:
[To be maintained during development]

- Issue #1: [Description] - Workaround: [solution]
- Issue #2: [Description] - Workaround: [solution]

Reporting Issues:
Users/testers can report via:

- Email: support@futsalbook.local
- GitHub Issues: [project repo]
- Classroom/in-person communication

Bug Fix Priority:

- Critical: App crash, data loss → Fix immediately
- High: Feature not working → Fix in next release
- Medium: UI glitches, performance → Fix in next version
- Low: Minor cosmetics → Fix when convenient

Version Support:

- V1.0.x: Supported (current version)
- V1.1.x: Supported when released
- Older versions: No longer supported after v2.0 release

Database Migration:

- V1 to V2 will require migration script
- User data preservation responsibility
- Manual export/import option available

================================================================================
END OF ANDROID PRODUCT REQUIREMENTS DOCUMENTATION
================================================================================
