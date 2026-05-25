from kivy.uix.screenmanager import Screen
from kivy.properties import ObjectProperty
from kivy.app import App
from kivy.metrics import dp

from kivymd.uix.card import MDCard
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel, MDIcon
from kivymd.uix.button import MDFillRoundFlatButton

class HistoryScreen(Screen):
    history_container = ObjectProperty(None)
    
    def on_enter(self):
        # Sync from cloud first to get latest statuses
        App.get_running_app().db.sync_from_cloud()
        self.load_history()
        
    def load_history(self):
        self.history_container.clear_widgets()
        
        app = App.get_running_app()
        user_id = app.current_user_id
        if not user_id:
            return
            
        db = app.db.get_connection()
        cursor = db.cursor()
        
        cursor.execute('''
            SELECT b.id, l.nama, b.tanggal, b.jam_mulai, b.jam_selesai, b.total_biaya, b.status 
            FROM booking b
            JOIN lapangan l ON b.lapangan_id = l.id
            WHERE b.user_id = ?
            ORDER BY b.tanggal DESC, b.jam_mulai DESC
        ''', (user_id,))
        
        bookings = cursor.fetchall()
        db.close()
        
        if not bookings:
            self.history_container.add_widget(MDLabel(text="Belum ada riwayat booking.", halign='center', theme_text_color='Secondary'))
            return
            
        for b in bookings:
            # Color & Icon logic based on status
            if b[6] == 'pending':
                status_color = (244/255.0, 196/255.0, 48/255.0, 1) # Yellow
                status_bg = (43/255.0, 33/255.0, 0, 1)
            elif b[6] == 'konfirmasi':
                status_color = (29/255.0, 185/255.0, 84/255.0, 1) # Green
                status_bg = (8/255.0, 43/255.0, 21/255.0, 1)
            else:
                status_color = (231/255.0, 76/255.0, 60/255.0, 1) # Red
                status_bg = (43/255.0, 10/255.0, 10/255.0, 1)

            card = MDCard(
                orientation='vertical',
                size_hint_y=None,
                height=dp(110),
                padding=dp(12),
                spacing=dp(4),
                md_bg_color=(16/255.0, 32/255.0, 48/255.0, 1),
                radius=[dp(12)],
                elevation=0,
                line_color=(26/255.0, 50/255.0, 72/255.0, 1)
            )
            
            # Header: Venue & Status
            header = MDBoxLayout(orientation='horizontal', size_hint_y=None, height=dp(24), spacing=dp(8))
            header.add_widget(MDIcon(icon="stadium", size_hint_x=None, width=dp(20), theme_text_color="Custom", text_color=(238/255.0, 242/255.0, 245/255.0, 1)))
            header.add_widget(MDLabel(text=f"[b]{b[1]}[/b]", markup=True, theme_text_color='Custom', text_color=(238/255.0, 242/255.0, 245/255.0, 1)))
            
            status_badge = MDBoxLayout(size_hint=(None, None), size=(dp(80), dp(20)), md_bg_color=status_bg, radius=[dp(5)])
            status_badge.add_widget(MDLabel(text=b[6].upper(), halign='center', font_style='Caption', bold=True, theme_text_color='Custom', text_color=status_color))
            header.add_widget(status_badge)
            card.add_widget(header)
            
            # Info: Date & Time
            info_box = MDBoxLayout(orientation='horizontal', size_hint_y=None, height=dp(20), spacing=dp(4))
            info_box.add_widget(MDIcon(icon="calendar", font_size="14sp", theme_text_color="Custom", text_color=(108/255.0, 142/255.0, 164/255.0, 1)))
            info_box.add_widget(MDLabel(text=f"{b[2]}", font_style='Caption', theme_text_color='Custom', text_color=(108/255.0, 142/255.0, 164/255.0, 1)))
            info_box.add_widget(MDIcon(icon="clock-outline", font_size="14sp", theme_text_color="Custom", text_color=(108/255.0, 142/255.0, 164/255.0, 1)))
            info_box.add_widget(MDLabel(text=f"{b[3]} - {b[4]}", font_style='Caption', theme_text_color='Custom', text_color=(108/255.0, 142/255.0, 164/255.0, 1)))
            card.add_widget(info_box)
            
            # Footer: Price & Action
            footer = MDBoxLayout(orientation='horizontal', size_hint_y=None, height=dp(32), spacing=dp(8))
            footer.add_widget(MDIcon(icon="cash", font_size="16sp", theme_text_color="Custom", text_color=(238/255.0, 242/255.0, 245/255.0, 1), pos_hint={"center_y": .5}))
            footer.add_widget(MDLabel(
                text=f"Rp {b[5]:,}",
                font_style='Subtitle2',
                bold=True,
                theme_text_color='Custom',
                text_color=(238/255.0, 242/255.0, 245/255.0, 1)
            ))
            
            if b[6] == 'pending':
                cancel_btn = MDFillRoundFlatButton(
                    text="Batalkan",
                    font_style='Caption',
                    md_bg_color=(43/255.0, 10/255.0, 10/255.0, 1),
                    text_color=(231/255.0, 76/255.0, 60/255.0, 1),
                    size_hint=(None, None),
                    size=(dp(80), dp(28)),
                    on_release=lambda x, bid=b[0]: self.batalkan_booking(bid)
                )
                footer.add_widget(cancel_btn)
                
            card.add_widget(footer)
            self.history_container.add_widget(card)

    def batalkan_booking(self, booking_id):
        app = App.get_running_app()
        db = app.db.get_connection()
        cursor = db.cursor()
        cursor.execute("UPDATE booking SET status='batal' WHERE id=?", (booking_id,))
        db.commit()
        db.close()
        self.load_history()
