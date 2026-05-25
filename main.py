import os
from kivy.app import App
from kivymd.app import MDApp
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.core.window import Window

from src.screens.login_screen import LoginScreen
from src.screens.register_screen import RegisterScreen

# Konfigurasi ukuran window menyerupai mobile (opsional, untuk testing di PC)
Window.size = (360, 640)

from src.screens.booking_screen import BookingScreen
from src.screens.history_screen import HistoryScreen
from src.screens.admin_screen import AdminScreen

class DashboardScreen(Screen):
    pass

class MainNavigationScreen(Screen):
    pass

class WindowManager(ScreenManager):
    pass

class FutsalBookApp(MDApp):
    current_user_id = None
    current_user_role = None

    def build(self):
        # Konfigurasi Tema
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Green"

        # Inisialisasi Database
        from src.database.db_manager import DatabaseManager
        self.db = DatabaseManager()
        self.db.initialize_database()
        
        # Load KV files
        Builder.load_file('kv/login.kv')
        Builder.load_file('kv/register.kv')
        Builder.load_file('kv/dashboard.kv')
        Builder.load_file('kv/booking.kv')
        Builder.load_file('kv/history.kv')
        Builder.load_file('kv/admin.kv')
        Builder.load_file('kv/main_navigation.kv')
        
        # Inisialisasi Screen Manager
        sm = WindowManager()
        sm.add_widget(LoginScreen(name='login'))
        sm.add_widget(RegisterScreen(name='register'))
        sm.add_widget(MainNavigationScreen(name='main_nav'))
        sm.add_widget(AdminScreen(name='admin'))
        
        return sm

if __name__ == '__main__':
    FutsalBookApp().run()
