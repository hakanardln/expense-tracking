# 💰 Expense Tracking - Automasi Pencatatan Keuangan Pribadi

Aplikasi desktop berbasis Python–Tkinter yang membantu pengguna mencatat dan mengelola transaksi harian (pemasukan dan pengeluaran) secara otomatis dan terstruktur. Sistem ini mengintegrasikan CRUD ke MySQL untuk penyimpanan data yang persisten, ditambah pengenalan suara (STT/Vosk) agar pengguna bisa memasukkan transaksi lewat ucapan (otomatis mengenali nominal, kategori, metode bayar, arus kas/flow, serta lokasi), dan voice-over (TTS) untuk membacakan ringkasan keuangan.

## ✨ Fitur Utama

- **🎨 Modern UI**: Tampilan antarmuka bersih dengan tema Light Mode dan layout berbasis kartu.
- **🎤 Voice Input (STT)**: Masukkan transaksi melalui suara dengan Vosk Speech Recognition. Otomatis mengenali:
  - Nominal transaksi
  - Kategori pengeluaran
  - Metode pembayaran
  - Arus kas (Pemasukan/Pengeluaran)
  - Lokasi transaksi
- **🔊 Voice Output (TTS)**: Mendengarkan ringkasan keuangan secara otomatis dengan Text-to-Speech.
- **💵 Saldo Awal**: Set saldo awal dan hitung sisa saldo secara real-time.
- **💳 Metode Pembayaran**: Pencatatan metode pembayaran (Tunai, Kartu Debit/Kredit, E-Wallet, Transfer Bank).
- **📍 Lokasi**: Pencatatan lokasi transaksi untuk tracking yang lebih detail.
- **📊 Spend Analysis**: Visualisasi pengeluaran per kategori dengan donut chart yang informatif.
- **🔐 Keamanan PIN**: Login aman menggunakan PIN dengan hash SHA-256 dan fitur **Reset PIN**.
- **📝 Manajemen Transaksi**: CRUD (Create, Read, Update, Delete) transaksi mudah dengan update real-time.
- **📈 Dashboard Ringkasan**: Kartu ringkasan Pemasukan, Pengeluaran, Saldo Awal, dan Sisa Saldo Real-time.
- **🐳 Docker Support**: Database MySQL dikelola via Docker Container.

## 🚀 Instalasi & Menjalankan

### Prasyarat
- Python 3.8+
- Docker & Docker Compose
- Microphone (untuk fitur Voice Input)
- Speaker/Headphone (untuk fitur Voice Output)

### 1. Setup Database (Docker)
Aplikasi ini menggunakan MySQL di dalam Docker pada port **3307**.
```bash
docker-compose up -d
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Download Vosk Model (untuk Voice Input) - **OPSIONAL**

> **Catatan**: Fitur Voice Input adalah opsional. Aplikasi tetap berfungsi penuh tanpa model Vosk.

**Opsi 1: Menggunakan Script Helper**
```bash
# Script akan mencoba beberapa URL alternatif
python download_vosk_model.py
```

**Opsi 2: Download Manual (Jika Script Gagal)**

Jika script gagal dengan error 404, lakukan download manual:

1. **Buka browser** dan kunjungi: https://alphacephei.com/vosk/models
2. **Download model**: `vosk-model-en-us-0.22.zip` (~1.5GB) ✅ **YANG INI TERSEDIA**
   - Model kecil (`vosk-model-small-en-us-0.22.zip`) mungkin tidak tersedia
3. **Buat folder** `models/` di project (jika belum ada)
4. **Extract** file zip ke folder `models/`
5. **Pastikan struktur**: `models/vosk-model-en-us-0.22/` (nama folder sesuai dengan file zip)

📖 **Panduan lengkap**: Lihat file `MANUAL_DOWNLOAD.md` untuk instruksi detail.

**Catatan Penting:**
- ✅ Model bahasa Inggris dapat mengenali kata kunci dalam bahasa Indonesia melalui keyword matching
- ✅ Aplikasi akan otomatis mencari model Indonesia atau Inggris di folder `models/`
- ✅ Jika model tidak ditemukan, aplikasi tetap berjalan tetapi fitur Voice Input akan dinonaktifkan
- ✅ Anda bisa berbicara dalam bahasa Indonesia atau Inggris, sistem akan mengenali kata kunci yang relevan

### 4. Install CustomTkinter (Manual jika perlu)
```bash
pip install customtkinter packaging
```

### 5. Jalankan Aplikasi
```bash
python main.py
```

## 📦 Struktur Project (MVC)
```
expense-tracking/
├── main.py                     # Entry point
├── docker-compose.yml          # Konfigurasi Database MySQL
├── expense_tracking/           # Source Code Utama
│   ├── main_app.py             # App Controller
│   ├── ui/                     # View Layer (CustomTkinter)
│   │   ├── login_window.py     # Login & Setup PIN
│   │   ├── main_window.py      # Dashboard Utama
│   │   └── analysis_window.py  # Fitur Spend Analysis
│   ├── database/               # Model Layer (MySQL)
│   │   ├── connection.py       # Database Connection
│   │   ├── user_model.py       # User & PIN Management
│   │   └── expense_model.py    # Transaction & Analytics
│   ├── utils/                  # Utilities
│   │   ├── voice_input.py      # Voice Input (STT) dengan Vosk
│   │   ├── voice_output.py     # Voice Output (TTS) dengan pyttsx3
│   │   ├── security.py         # PIN hashing & verification
│   │   ├── validators.py       # Data validation
│   │   └── formatters.py      # Data formatting
│   └── config/                 # Konfigurasi (Settings)
└── tests/                      # Unit tests
```

## 🔧 Penggunaan

### Pertama Kali
1. Pastikan Docker container database sudah berjalan (`docker-compose up -d`).
2. Jalankan aplikasi.
3. Anda akan diminta membuat **PIN Baru** (4-6 digit).
4. Masuk ke Dashboard Utama.
5. Set **Saldo Awal** dengan klik tombol "Set" pada kartu Saldo Awal.

### Menggunakan Voice Input (STT)
1. Klik tombol **"🎤 Voice"** pada form input transaksi.
2. Ucapkan transaksi Anda, contoh:
   - "Beli makan siang lima puluh ribu rupiah di restoran dengan tunai"
   - "Pemasukan gaji bulanan sepuluh juta rupiah"
   - "Bayar tagihan listrik dua ratus ribu di bank dengan transfer"
3. Sistem akan otomatis mengenali:
   - Nominal: 50000, 10000000, 200000
   - Kategori: Makanan, Tagihan
   - Metode: Tunai, Transfer Bank
   - Tipe: Pengeluaran, Pemasukan
   - Lokasi: restoran, bank
4. Klik **"⏹️ Stop"** untuk menghentikan recording.
5. Review data yang terisi otomatis, lalu klik **"💾 Simpan"**.

### Mendengarkan Ringkasan (TTS)
1. Klik tombol **"🔊 Bacakan"** pada kartu summary.
2. Aplikasi akan membacakan ringkasan keuangan Anda:
   - Saldo awal
   - Total pemasukan
   - Total pengeluaran
   - Sisa saldo

### Fitur Analisis
1. Klik tombol **"📊 Analisis"** di pojok kanan atas dashboard.
2. Lihat grafik breakdown pengeluaran per kategori dengan donut chart.
3. Gunakan tombol panah untuk melihat bulan sebelumnya/selanjutnya.

### Set Saldo Awal
1. Klik tombol **"Set"** pada kartu Saldo Awal di bagian bawah.
2. Masukkan jumlah saldo awal Anda.
3. Klik **"Simpan"**.
4. Sisa saldo akan otomatis dihitung: Saldo Awal + (Pemasukan - Pengeluaran).

### Reset PIN
1. Klik tombol **"⚙️ Pengaturan"**.
2. Pilih **"Reset PIN"**.
3. Restart aplikasi untuk membuat PIN baru.

### Daily Use
1. Login dengan PIN
2. Tambah transaksi (manual atau via voice)
3. Lihat ringkasan keuangan real-time
4. Dengarkan ringkasan dengan TTS (opsional)
5. Analisis pengeluaran per kategori

## 🧪 Testing
```bash
python -m pytest tests/
```

## 📄 License

MIT License

## 👤 Author

Your Name - your.email@example.com