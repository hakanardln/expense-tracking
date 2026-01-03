# 🎤 Setup Voice Input (STT)

## Masalah: Model Bahasa Indonesia Tidak Tersedia

Jika Anda tidak menemukan model bahasa Indonesia untuk Vosk, jangan khawatir! Aplikasi ini dirancang untuk bekerja dengan **model bahasa Inggris** sebagai alternatif yang lebih mudah ditemukan.

## ✅ Solusi: Gunakan Model Bahasa Inggris

### Mengapa Model Bahasa Inggris Bisa Digunakan?

Aplikasi menggunakan **keyword matching** untuk mengenali informasi dari transkripsi suara. Jadi meskipun modelnya bahasa Inggris, sistem tetap bisa mengenali kata kunci dalam bahasa Indonesia seperti:
- "makanan", "belanja", "transportasi"
- "tunai", "debit", "transfer"
- "pemasukan", "pengeluaran"
- Nominal: "lima puluh ribu", "seratus ribu"

### Cara Download Model Bahasa Inggris

**Metode 1: Menggunakan Script (Paling Mudah)**
```bash
python download_vosk_model.py
```

Script akan otomatis download model bahasa Inggris (`vosk-model-small-en-us-0.22`).

**Metode 2: Download Manual**

1. Kunjungi: https://alphacephei.com/vosk/models
2. Download: **vosk-model-small-en-us-0.22.zip** (~40MB)
3. Extract ke folder `models/` di project Anda
4. Pastikan struktur folder: `models/vosk-model-small-en-us-0.22/`

**Metode 3: Menggunakan wget/curl (Linux/Mac)**
```bash
mkdir -p models
cd models
wget https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.22.zip
unzip vosk-model-small-en-us-0.22.zip
rm vosk-model-small-en-us-0.22.zip
```

## 🎯 Cara Menggunakan Voice Input

1. **Pastikan model sudah terinstall** di folder `models/`
2. **Jalankan aplikasi**: `python main.py`
3. **Klik tombol "🎤 Voice"** pada form input transaksi
4. **Berbicara** dengan jelas, contoh:
   - "Beli makan lima puluh ribu rupiah di restoran dengan tunai"
   - "Pemasukan gaji sepuluh juta rupiah"
   - "Bayar tagihan listrik dua ratus ribu dengan transfer bank"
5. **Klik "⏹️ Stop"** setelah selesai berbicara
6. **Review data** yang terisi otomatis
7. **Klik "💾 Simpan"** untuk menyimpan transaksi

## 💡 Tips Penggunaan

- **Berbicara dengan jelas** dan tidak terlalu cepat
- **Sebutkan nominal** dengan jelas: "lima puluh ribu", "seratus ribu", dll
- **Sebutkan kategori**: makanan, belanja, transportasi, dll
- **Sebutkan metode pembayaran**: tunai, debit, transfer, dll
- **Sebutkan lokasi** (opsional): "di restoran", "di mall", dll

## 🔍 Troubleshooting

**Problem: Voice Input tidak berfungsi**
- ✅ Pastikan model sudah terinstall di folder `models/`
- ✅ Pastikan microphone terhubung dan berfungsi
- ✅ Cek console untuk pesan error

**Problem: Model tidak dikenali**
- ✅ Pastikan struktur folder benar: `models/vosk-model-small-en-us-0.22/`
- ✅ Cek apakah ada file `am/`, `graph/`, `conf/` di dalam folder model

**Problem: Transkripsi tidak akurat**
- ✅ Berbicara lebih jelas dan perlahan
- ✅ Gunakan kata kunci yang didukung (lihat daftar di atas)
- ✅ Pastikan lingkungan tidak terlalu berisik

## 📝 Daftar Kata Kunci yang Didukung

### Kategori:
- Makanan: "makanan", "makan", "restoran", "food", "restaurant"
- Transportasi: "transportasi", "bensin", "gas", "transport", "fuel"
- Belanja: "belanja", "shopping"
- Tagihan: "tagihan", "listrik", "bill", "electricity"
- Hiburan: "hiburan", "nonton", "entertainment", "movie"
- Kesehatan: "kesehatan", "obat", "dokter", "health", "medicine"
- Pendidikan: "pendidikan", "sekolah", "kuliah", "education", "school"

### Metode Pembayaran:
- Tunai: "tunai", "cash"
- Debit: "debit", "kartu debit", "debit card"
- Kredit: "kredit", "kartu kredit", "credit card"
- E-Wallet: "ewallet", "e-wallet", "gopay", "ovo", "dana"
- Transfer: "transfer", "bank", "bank transfer"

### Arus Kas:
- Pemasukan: "pemasukan", "masuk", "gaji", "income", "salary"
- Pengeluaran: "pengeluaran", "keluar", "beli", "bayar", "expense", "buy", "pay"

