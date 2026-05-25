-- ================================================================================
-- SUPABASE DATABASE SCHEMA FOR FUTSALBOOK
-- Jalankan script ini di SQL Editor Supabase untuk menyiapkan database cloud.
-- ================================================================================

-- 1. Tabel Lapangan
CREATE TABLE IF NOT EXISTS public.lapangan (
    id SERIAL PRIMARY KEY,
    nama TEXT NOT NULL,
    jenis TEXT NOT NULL,
    harga_perjam INTEGER NOT NULL,
    is_active BOOLEAN DEFAULT true,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 2. Tabel Users (Menghubungkan dengan Supabase Auth)
CREATE TABLE IF NOT EXISTS public.users (
    id UUID PRIMARY KEY REFERENCES auth.users(id) ON DELETE CASCADE,
    username TEXT UNIQUE NOT NULL,
    nama_lengkap TEXT NOT NULL,
    no_hp TEXT NOT NULL,
    role TEXT NOT NULL DEFAULT 'customer',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 3. Tabel Booking
CREATE TABLE IF NOT EXISTS public.booking (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES auth.users(id) ON DELETE CASCADE,
    lapangan_id INTEGER REFERENCES public.lapangan(id),
    tanggal DATE NOT NULL,
    jam_mulai TIME NOT NULL,
    jam_selesai TIME NOT NULL,
    total_biaya INTEGER NOT NULL,
    status TEXT DEFAULT 'pending' CHECK (status IN ('pending', 'konfirmasi', 'batal')),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 4. Aktifkan Row Level Security (RLS) - Opsional untuk Keamanan
-- Untuk kemudahan awal, kita ijinkan semua akses (bisa diperketat nanti)
ALTER TABLE public.lapangan ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.users ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.booking ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Allow public read access" ON public.lapangan FOR SELECT USING (true);
CREATE POLICY "Allow individual read and write" ON public.users FOR ALL USING (auth.uid() = id);
CREATE POLICY "Allow individual read and write" ON public.booking FOR ALL USING (auth.uid() = user_id);

-- 5. Isi Data Lapangan Awal
INSERT INTO public.lapangan (nama, jenis, harga_perjam) VALUES 
('Lapangan A', 'Indoor', 50000),
('Lapangan B', 'Outdoor', 40000),
('Lapangan C', 'Indoor', 55000)
ON CONFLICT (id) DO NOTHING;

-- ================================================================================
-- SELESAI
-- ================================================================================
