import datetime
from kivy.uix.screenmanager import Screen
from kivy.properties import ObjectProperty
from kivy.app import App

class BookingScreen(Screen):
    lapangan_spinner = ObjectProperty(None)
    tanggal_input = ObjectProperty(None)
    jam_mulai_input = ObjectProperty(None)
    jam_selesai_input = ObjectProperty(None)
    status_label = ObjectProperty(None)
    booking_btn = ObjectProperty(None)
    
    lapangan_dict = {} # { nama: id }
    lapangan_harga = {} # { id: harga }
    
    current_calculated_cost = 0
    current_lapangan_id = None
    current_durasi = 0
    
    def load_data(self):
        # Load data lapangan saat masuk layar ini
        app = App.get_running_app()
        
        # Sync dari cloud agar data lapangan terbaru ada di lokal
        if app.db.supabase:
            app.db.sync_from_cloud()
        
        db = app.db.get_connection()
        cursor = db.cursor()
        
        cursor.execute("SELECT id, nama, harga_perjam FROM lapangan WHERE is_active=1")
        lapangan_list = cursor.fetchall()
        
        spinner_values = []
        self.lapangan_dict = {}
        self.lapangan_harga = {}
        
        for l in lapangan_list:
            nama_lapangan = l[1]
            spinner_values.append(nama_lapangan)
            self.lapangan_dict[nama_lapangan] = l[0]
            self.lapangan_harga[l[0]] = l[2]
            
        if spinner_values:
            self.lapangan_spinner.values = spinner_values
            if not self.lapangan_spinner.text or self.lapangan_spinner.text == 'Pilih Lapangan':
                self.lapangan_spinner.text = spinner_values[0]
                
        if not self.tanggal_input.text:
            self.tanggal_input.text = datetime.date.today().strftime('%Y-%m-%d')
            
        db.close()
        self.reset_status()

    def on_enter(self):
        self.load_data()

    def reset_status(self):
        if self.status_label:
            self.status_label.text = ""
        if self.booking_btn:
            self.booking_btn.disabled = True

    def cek_ketersediaan(self):
        nama_lapangan = self.lapangan_spinner.text
        tanggal = self.tanggal_input.text.strip()
        jam_mulai = self.jam_mulai_input.text.strip()
        jam_selesai = self.jam_selesai_input.text.strip()
        
        if nama_lapangan == 'Pilih Lapangan' or not all([tanggal, jam_mulai, jam_selesai]):
            self.status_label.text = "[color=ff0000]Mohon lengkapi semua data![/color]"
            return
            
        try:
            # Validasi format tanggal & jam
            datetime.datetime.strptime(tanggal, '%Y-%m-%d')
            mulai_time = datetime.datetime.strptime(jam_mulai, '%H:%M')
            selesai_time = datetime.datetime.strptime(jam_selesai, '%H:%M')
            
            durasi_td = selesai_time - mulai_time
            durasi_jam = durasi_td.total_seconds() / 3600.0
            
            if durasi_jam <= 0:
                self.status_label.text = "[color=ff0000]Jam selesai harus setelah jam mulai![/color]"
                return
                
            if durasi_jam < 1:
                self.status_label.text = "[color=ff0000]Durasi minimal 1 jam![/color]"
                return
                
            durasi_jam = int(durasi_jam)
            
        except ValueError:
            self.status_label.text = "[color=ff0000]Format tanggal (YYYY-MM-DD) atau jam (HH:MM) salah![/color]"
            return

        lapangan_id = self.lapangan_dict.get(nama_lapangan)
        harga_perjam = self.lapangan_harga.get(lapangan_id)
        total_biaya = durasi_jam * harga_perjam

        app = App.get_running_app()
        db = app.db.get_connection()
        cursor = db.cursor()
        
        # Cek apakah ada booking yang tumpang tindih
        # Logic overlap: jam_mulai_baru < jam_selesai_lama AND jam_selesai_baru > jam_mulai_lama
        cursor.execute('''
            SELECT id FROM booking 
            WHERE lapangan_id=? AND tanggal=? AND status != 'batal'
            AND (? < jam_selesai AND ? > jam_mulai)
        ''', (lapangan_id, tanggal, jam_mulai, jam_selesai))
        
        conflict = cursor.fetchone()
        db.close()
        
        if conflict:
            self.status_label.text = "[color=ff0000]PENUH: Lapangan sudah dibooking pada waktu tersebut![/color]"
            self.booking_btn.disabled = True
        else:
            self.status_label.text = f"[color=00ff00]TERSEDIA[/color]\nDurasi: {durasi_jam} jam\nHarga/Jam: Rp {harga_perjam}\nTotal: Rp {total_biaya}"
            self.current_calculated_cost = total_biaya
            self.current_lapangan_id = lapangan_id
            self.current_durasi = durasi_jam
            self.booking_btn.disabled = False
            
    def buat_booking(self):
        tanggal = self.tanggal_input.text.strip()
        jam_mulai = self.jam_mulai_input.text.strip()
        jam_selesai = self.jam_selesai_input.text.strip()
        
        app = App.get_running_app()
        user_id = app.current_user_id
        
        if not user_id:
            self.status_label.text = "[color=ff0000]Error: Anda belum login![/color]"
            return
            
        harga_perjam = self.lapangan_harga[self.current_lapangan_id]
        
        db = app.db.get_connection()
        cursor = db.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO booking (user_id, lapangan_id, tanggal, jam_mulai, jam_selesai, durasi_jam, harga_perjam, total_biaya, status, is_synced)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'pending', 0)
            ''', (user_id, self.current_lapangan_id, tanggal, jam_mulai, jam_selesai, self.current_durasi, harga_perjam, self.current_calculated_cost))
            
            db.commit()
            self.status_label.text = "[color=00ff00]Booking berhasil! Menunggu verifikasi admin.[/color]"
            self.booking_btn.disabled = True
            
            # Trigger Sync to Cloud
            app.db.sync_booking_to_cloud()
            
        except Exception as e:
            self.status_label.text = f"[color=ff0000]Error DB: {str(e)}[/color]"
            
        db.close()
