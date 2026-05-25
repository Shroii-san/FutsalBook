from kivy.uix.screenmanager import Screen
from kivy.properties import ObjectProperty
from kivy.app import App
from kivy.metrics import dp

from kivymd.uix.card import MDCard
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel, MDIcon
from kivymd.uix.button import MDFillRoundFlatButton, MDRaisedButton
from kivymd.uix.dialog import MDDialog
from kivymd.uix.textfield import MDTextField

class AdminScreen(Screen):
    admin_container = ObjectProperty(None)
    venue_container = ObjectProperty(None)
    dialog = None
    
    def on_enter(self):
        # Default load
        self.load_all_bookings()
        
    def load_all_bookings(self):
        self.admin_container.clear_widgets()
        app = App.get_running_app()
        app.db.sync_from_cloud()
        
        db = app.db.get_connection()
        cursor = db.cursor()
        
        cursor.execute('''
            SELECT b.id, u.nama_lengkap, l.nama, b.tanggal, b.jam_mulai, b.jam_selesai, b.total_biaya, b.status, b.remote_id
            FROM booking b
            JOIN lapangan l ON b.lapangan_id = l.id
            JOIN users u ON b.user_id = u.id
            WHERE b.status = 'pending'
            ORDER BY b.tanggal ASC, b.jam_mulai ASC
        ''')
        
        bookings = cursor.fetchall()
        db.close()
        
        if not bookings:
            self.admin_container.add_widget(MDLabel(text="Tidak ada booking pending.", halign='center', theme_text_color='Secondary'))
            return
            
        for b in bookings:
            card = self.create_booking_card(b)
            self.admin_container.add_widget(card)

    def create_booking_card(self, b):
        card = MDCard(
            orientation='vertical', size_hint_y=None, height=dp(130),
            padding=dp(12), spacing=dp(8), md_bg_color=(16/255.0, 32/255.0, 48/255.0, 1),
            radius=[dp(12)], elevation=0, line_color=(26/255.0, 50/255.0, 72/255.0, 1)
        )
        # Header
        header = MDBoxLayout(orientation='horizontal', size_hint_y=None, height=dp(24), spacing=dp(8))
        header.add_widget(MDIcon(icon="account", size_hint_x=None, width=dp(20), theme_text_color="Custom", text_color=(238/255.0, 242/255.0, 245/255.0, 1)))
        header.add_widget(MDLabel(text=f"[b]{b[1]}[/b]", markup=True, theme_text_color='Custom', text_color=(238/255.0, 242/255.0, 245/255.0, 1)))
        card.add_widget(header)
        
        # Info
        info = MDLabel(text=f"🏟️ {b[2]}  •  📅 {b[3]}  •  🕐 {b[4]} - {b[5]}", font_style='Caption', theme_text_color='Custom', text_color=(108/255.0, 142/255.0, 164/255.0, 1), size_hint_y=None, height=dp(20))
        card.add_widget(info)
        
        # Actions
        actions = MDBoxLayout(orientation='horizontal', spacing=dp(12), size_hint_y=None, height=dp(36))
        actions.add_widget(MDFillRoundFlatButton(text="Konfirmasi", md_bg_color=(8/255.0, 43/255.0, 21/255.0, 1), text_color=(29/255.0, 185/255.0, 84/255.0, 1), size_hint_x=0.5, on_release=lambda x: self.update_status(b[0], 'konfirmasi', b[8])))
        actions.add_widget(MDFillRoundFlatButton(text="Tolak", md_bg_color=(43/255.0, 10/255.0, 10/255.0, 1), text_color=(231/255.0, 76/255.0, 60/255.0, 1), size_hint_x=0.5, on_release=lambda x: self.update_status(b[0], 'batal', b[8])))
        card.add_widget(actions)
        return card

    def update_status(self, booking_id, new_status, remote_id):
        app = App.get_running_app()
        db = app.db.get_connection()
        cursor = db.cursor()
        cursor.execute("UPDATE booking SET status=? WHERE id=?", (new_status, booking_id))
        db.commit()
        db.close()
        
        if app.db.supabase and remote_id:
            try:
                app.db.supabase.table("booking").update({"status": new_status}).eq("id", remote_id).execute()
            except Exception as e: print(f"Cloud update error: {e}")
        self.load_all_bookings()

    def load_all_venues(self):
        self.venue_container.clear_widgets()
        app = App.get_running_app()
        db = app.db.get_connection()
        cursor = db.cursor()
        cursor.execute("SELECT id, nama, jenis, harga_perjam, is_active FROM lapangan")
        venues = cursor.fetchall()
        db.close()

        for v in venues:
            card = MDCard(
                orientation='horizontal', size_hint_y=None, height=dp(80),
                padding=dp(12), spacing=dp(12), md_bg_color=(16/255.0, 32/255.0, 48/255.0, 1),
                radius=[dp(12)], elevation=0
            )
            v_info = MDBoxLayout(orientation='vertical')
            v_info.add_widget(MDLabel(text=f"[b]{v[1]}[/b] ({v[2]})", markup=True, theme_text_color='Custom', text_color=(238/255.0, 242/255.0, 245/255.0, 1)))
            v_info.add_widget(MDLabel(text=f"Rp {v[3]:,}/jam", font_style='Caption', theme_text_color='Secondary'))
            card.add_widget(v_info)
            
            card.add_widget(MDIconButton(icon="delete", theme_text_color="Error", on_release=lambda x, vid=v[0]: self.delete_venue(vid)))
            self.venue_container.add_widget(card)

    def show_add_venue_dialog(self):
        if not self.dialog:
            self.content = MDBoxLayout(orientation="vertical", spacing="12dp", size_hint_y=None, height="200dp")
            self.nama_field = MDTextField(hint_text="Nama Lapangan")
            self.jenis_field = MDTextField(hint_text="Jenis (Indoor/Outdoor)")
            self.harga_field = MDTextField(hint_text="Harga per Jam", input_filter="int")
            self.content.add_widget(self.nama_field); self.content.add_widget(self.jenis_field); self.content.add_widget(self.harga_field)
            
            self.dialog = MDDialog(
                title="Tambah Lapangan Baru", type="custom", content_cls=self.content,
                buttons=[
                    MDRaisedButton(text="BATAL", on_release=lambda x: self.dialog.dismiss()),
                    MDRaisedButton(text="SIMPAN", on_release=lambda x: self.add_venue())
                ]
            )
        self.dialog.open()

    def add_venue(self):
        nama = self.nama_field.text; jenis = self.jenis_field.text; harga = self.harga_field.text
        if not all([nama, jenis, harga]): return
        
        app = App.get_running_app()
        db = app.db.get_connection()
        cursor = db.cursor()
        cursor.execute("INSERT INTO lapangan (nama, jenis, harga_perjam) VALUES (?, ?, ?)", (nama, jenis, int(harga)))
        new_id = cursor.lastrowid
        db.commit(); db.close()
        
        if app.db.supabase:
            try: app.db.supabase.table("lapangan").insert({"id": new_id, "nama": nama, "jenis": jenis, "harga_perjam": int(harga)}).execute()
            except Exception as e: print(f"Cloud insert error: {e}")
            
        self.dialog.dismiss(); self.load_all_venues()

    def delete_venue(self, venue_id):
        app = App.get_running_app()
        db = app.db.get_connection()
        cursor = db.cursor()
        cursor.execute("DELETE FROM lapangan WHERE id=?", (venue_id,))
        db.commit(); db.close()
        
        if app.db.supabase:
            try: app.db.supabase.table("lapangan").delete().eq("id", venue_id).execute()
            except Exception as e: print(f"Cloud delete error: {e}")
        self.load_all_venues()

from kivymd.uix.button import MDIconButton
