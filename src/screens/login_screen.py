import hashlib
from kivy.uix.screenmanager import Screen
from kivy.properties import ObjectProperty
from kivy.app import App

class LoginScreen(Screen):
    username_input = ObjectProperty(None)
    password_input = ObjectProperty(None)
    error_label = ObjectProperty(None)

    def do_login(self):
        username = self.username_input.text.strip()
        password = self.password_input.text.strip()
        
        if not username or not password:
            self.error_label.text = "Username dan Password harus diisi!"
            return

        app = App.get_running_app()
        db_mgr = app.db
        
        # 1. Try Supabase Login (Online)
        email = f"{username}@futsal.local"
        online_success = False
        remote_id = None
        
        if db_mgr.supabase:
            try:
                res = db_mgr.supabase.auth.sign_in_with_password({
                    "email": email,
                    "password": password
                })
                if res.user:
                    online_success = True
                    remote_id = res.user.id
            except Exception:
                # Fallback to local if offline or error
                pass

        # 2. Local verification (as fallback or to get local metadata)
        db = db_mgr.get_connection()
        cursor = db.cursor()
        
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        cursor.execute("SELECT id, role, remote_id FROM users WHERE username=? AND password=?", (username, hashed_password))
        user = cursor.fetchone()
        
        if user or online_success:
            # If online success but no local user, we should create one (Sync pull)
            if not user and online_success:
                # Simplified: usually you'd fetch profile data here
                cursor.execute('''
                    INSERT INTO users (username, password, nama_lengkap, no_hp, remote_id)
                    VALUES (?, ?, ?, ?, ?)
                ''', (username, hashed_password, 'Online User', '-', remote_id))
                db.commit()
                cursor.execute("SELECT id, role, remote_id FROM users WHERE username=?", (username,))
                user = cursor.fetchone()
            
            # Update remote_id if sync happened
            if online_success and user and not user[2]:
                cursor.execute("UPDATE users SET remote_id=? WHERE id=?", (remote_id, user[0]))
                db.commit()

            app.current_user_id = user[0]
            app.current_user_role = user[1]
            self.error_label.text = ""
            self.username_input.text = ""
            self.password_input.text = ""
            
            # Trigger sync after login
            if online_success:
                db_mgr.sync_booking_to_cloud()

            if user[1] == 'admin':
                self.manager.current = 'admin'
            else:
                self.manager.current = 'main_nav'
        else:
            self.error_label.text = "Username atau password salah!"
            
        db.close()
