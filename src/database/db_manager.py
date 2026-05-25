import sqlite3
import os
import hashlib

try:
    from supabase import create_client, Client
    SUPABASE_AVAILABLE = True
except ImportError:
    SUPABASE_AVAILABLE = False
    Client = None

try:
    from src.database.config import SUPABASE_URL, SUPABASE_KEY
except ImportError:
    SUPABASE_URL = ""
    SUPABASE_KEY = ""

class DatabaseManager:
    def __init__(self):
        self.db_path = 'futsal_booking.db'
        self.supabase: Client = None
        if SUPABASE_AVAILABLE and SUPABASE_URL and SUPABASE_KEY:
            try:
                self.supabase = create_client(SUPABASE_URL, SUPABASE_KEY)
            except Exception as e:
                print(f"Error connecting to Supabase: {e}")

    def get_connection(self):
        return sqlite3.connect(self.db_path)

    def initialize_database(self):
        conn = self.get_connection()
        cursor = conn.cursor()

        # Tabel: users (Extending for Online Sync)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                remote_id TEXT UNIQUE, -- Supabase UUID
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL, -- Local fallback
                nama_lengkap TEXT NOT NULL,
                no_hp TEXT NOT NULL,
                role TEXT NOT NULL DEFAULT 'customer',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_login TIMESTAMP
            )
        ''')

        # Tabel: lapangan
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS lapangan (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nama TEXT NOT NULL,
                jenis TEXT NOT NULL,
                harga_perjam INTEGER NOT NULL,
                is_active INTEGER DEFAULT 1,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        # Tabel: booking (Added remote_id and is_synced)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS booking (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                remote_id TEXT UNIQUE, -- Supabase UUID
                user_id INTEGER,
                lapangan_id INTEGER,
                tanggal TEXT NOT NULL,
                jam_mulai TEXT NOT NULL,
                jam_selesai TEXT NOT NULL,
                durasi_jam INTEGER NOT NULL,
                harga_perjam INTEGER NOT NULL,
                total_biaya INTEGER NOT NULL,
                status TEXT DEFAULT 'pending',
                is_synced INTEGER DEFAULT 0, -- 0: No, 1: Yes
                catatan TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users (id),
                FOREIGN KEY (lapangan_id) REFERENCES lapangan (id)
            )
        ''')

        # Sample Data Initialization: Admin User
        cursor.execute("SELECT COUNT(*) FROM users WHERE username='admin'")
        if cursor.fetchone()[0] == 0:
            admin_pwd = hashlib.sha256('admin123'.encode()).hexdigest()
            cursor.execute('''
                INSERT INTO users (username, password, nama_lengkap, no_hp, role)
                VALUES (?, ?, ?, ?, ?)
            ''', ('admin', admin_pwd, 'Admin Panel', '0812345678', 'admin'))

        # Sample Data Initialization: Lapangan Default
        cursor.execute("SELECT COUNT(*) FROM lapangan")
        if cursor.fetchone()[0] == 0:
            cursor.executemany('''
                INSERT INTO lapangan (nama, jenis, harga_perjam)
                VALUES (?, ?, ?)
            ''', [
                ('Lapangan A', 'Indoor', 50000),
                ('Lapangan B', 'Outdoor', 40000),
                ('Lapangan C', 'Indoor', 55000)
            ])

        conn.commit()

        # --- MIGRATION LOGIC (Add missing columns for existing users) ---
        cursor.execute("PRAGMA table_info(users)")
        columns = [column[1] for column in cursor.fetchall()]
        if 'remote_id' not in columns:
            try:
                cursor.execute('ALTER TABLE users ADD COLUMN remote_id TEXT')
                cursor.execute('CREATE UNIQUE INDEX IF NOT EXISTS idx_users_remote_id ON users(remote_id)')
            except sqlite3.OperationalError:
                pass 

        # --- MIGRATION LOGIC (Add missing columns for existing bookings) ---
        cursor.execute("PRAGMA table_info(booking)")
        columns = [column[1] for column in cursor.fetchall()]
        if 'remote_id' not in columns:
            try:
                cursor.execute('ALTER TABLE booking ADD COLUMN remote_id TEXT')
                cursor.execute('CREATE UNIQUE INDEX IF NOT EXISTS idx_booking_remote_id ON booking(remote_id)')
            except sqlite3.OperationalError:
                pass
        if 'is_synced' not in columns:
            try:
                cursor.execute('ALTER TABLE booking ADD COLUMN is_synced INTEGER DEFAULT 0')
            except sqlite3.OperationalError:
                pass

        conn.commit()
        conn.close()

    def sync_booking_to_cloud(self):
        """Pushes local bookings that are not synced to Supabase."""
        if not self.supabase:
            return False
            
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Ambil data yang belum tersinkron
        cursor.execute('''
            SELECT b.id, b.lapangan_id, b.tanggal, b.jam_mulai, b.jam_selesai, b.total_biaya, b.status, u.remote_id as user_uuid 
            FROM booking b
            JOIN users u ON b.user_id = u.id
            WHERE b.is_synced = 0 AND u.remote_id IS NOT NULL
        ''')
        
        rows = cursor.fetchall()
        for row in rows:
            # Map sqlite data to supabase schema
            data = {
                "user_id": row[7], # user_uuid
                "lapangan_id": row[1],
                "tanggal": row[2],
                "jam_mulai": row[3],
                "jam_selesai": row[4],
                "total_biaya": row[5],
                "status": row[6]
            }
            
            try:
                res = self.supabase.table("booking").insert(data).execute()
                if res.data:
                    # Mark as synced and store remote_id
                    remote_uuid = res.data[0]['id']
                    cursor.execute("UPDATE booking SET is_synced=1, remote_id=? WHERE id=?", (remote_uuid, row[0]))
            except Exception as e:
                print(f"Sync error: {e}")
                
        conn.commit()
        conn.close()
        return True

    def sync_from_cloud(self):
        """Fetches data from Supabase to update local SQLite."""
        if not self.supabase:
            return False

        conn = self.get_connection()
        cursor = conn.cursor()

        # 1. Sync Lapangan (Always pull latest)
        try:
            res = self.supabase.table("lapangan").select("*").execute()
            for item in res.data:
                cursor.execute('''
                    INSERT OR REPLACE INTO lapangan (id, nama, jenis, harga_perjam, is_active)
                    VALUES (?, ?, ?, ?, ?)
                ''', (item['id'], item['nama'], item['jenis'], item['harga_perjam'], 1 if item['is_active'] else 0))
        except Exception as e:
            print(f"Sync error (lapangan): {e}")

        # 2. Sync Bookings (Pull relevant for this user)
        # Note: In a real app, you'd filter by user_id or use a 'last_synced_at' timestamp
        try:
            # Get local user uuid mapping
            cursor.execute("SELECT id, remote_id FROM users WHERE remote_id IS NOT NULL")
            user_map = {row[1]: row[0] for row in cursor.fetchall()}
            
            res = self.supabase.table("booking").select("*").execute()
            for item in res.data:
                local_user_id = user_map.get(item['user_id'])
                if local_user_id:
                    cursor.execute('''
                        INSERT INTO booking (remote_id, user_id, lapangan_id, tanggal, jam_mulai, jam_selesai, durasi_jam, harga_perjam, total_biaya, status, is_synced)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
                        ON CONFLICT(remote_id) DO UPDATE SET
                            status = excluded.status,
                            updated_at = CURRENT_TIMESTAMP
                    ''', (
                        item['id'], local_user_id, item['lapangan_id'], 
                        item['tanggal'], item['jam_mulai'], item['jam_selesai'],
                        1, 0, item['total_biaya'], item['status'] # durasi/harga placeholder if not in supabase
                    ))
        except Exception as e:
            print(f"Sync error (booking): {e}")

        conn.commit()
        conn.close()
        return True
