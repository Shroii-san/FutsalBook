import hashlib
from kivy.uix.screenmanager import Screen
from kivy.properties import ObjectProperty
from kivy.app import App

class RegisterScreen(Screen):
    fullname_input = ObjectProperty(None)
    username_input = ObjectProperty(None)
    phone_input = ObjectProperty(None)
    password_input = ObjectProperty(None)
    error_label = ObjectProperty(None)

    def do_register(self):
        fullname = self.fullname_input.text.strip()
        username = self.username_input.text.strip()
        phone = self.phone_input.text.strip()
        password = self.password_input.text.strip()
        
        if not all([fullname, username, phone, password]):
            self.error_label.text = "Semua field harus diisi!"
            return
            
        if len(password) < 6:
            self.error_label.text = "Password minimal 6 karakter!"
            return
            
        app = App.get_running_app()
        db_mgr = app.db
        
        # 1. Register to Supabase Auth (Online)
        # Note: Supabase requires email. Mapping username to email format.
        email = f"{username}@futsal.local"
        remote_id = None
        
        if db_mgr.supabase:
            try:
                res = db_mgr.supabase.auth.sign_up({
                    "email": email,
                    "password": password,
                    "options": {
                        "data": {
                            "full_name": fullname,
                            "username": username,
                            "phone": phone
                        }
                    }
                })
                if res.user:
                    remote_id = res.user.id
            except Exception as e:
                self.error_label.text = f"Cloud error: {str(e)}"
                return

        # 2. Local fallback/cache
        db = db_mgr.get_connection()
        cursor = db.cursor()
        
        # Cek username lokal
        cursor.execute("SELECT id FROM users WHERE username=?", (username,))
        if cursor.fetchone():
            self.error_label.text = "Username sudah terdaftar!"
            db.close()
            return
            
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        
        try:
            cursor.execute('''
                INSERT INTO users (username, password, nama_lengkap, no_hp, role, remote_id)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (username, hashed_password, fullname, phone, 'customer', remote_id))
            db.commit()
            
            # Reset fields & redirect
            self.error_label.text = ""
            self.fullname_input.text = ""
            self.username_input.text = ""
            self.phone_input.text = ""
            self.password_input.text = ""
            
            self.manager.current = 'login'
        except Exception as e:
            self.error_label.text = f"Local DB error: {str(e)}"
            
        db.close()
