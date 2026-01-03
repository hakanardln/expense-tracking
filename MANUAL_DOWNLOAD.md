# 📥 Panduan Download Model Vosk Manual

Karena URL download otomatis mungkin tidak tersedia, berikut panduan lengkap untuk download manual.

## 🎯 Langkah-Langkah Download Manual

### Opsi 1: Download dari Website Resmi (Recommended)

1. **Buka browser** dan kunjungi:
   - **Website utama**: https://alphacephei.com/vosk/models
   - **GitHub Releases**: https://github.com/alphacephei/vosk-model/releases

2. **Pilih model yang sesuai:**
   
   **Untuk Bahasa Inggris (Rekomendasi):**
   - `vosk-model-en-us-0.22.zip` (~1.5GB) - **YANG INI TERSEDIA** ✅
   - `vosk-model-small-en-us-0.22.zip` (~40MB) - Mungkin tidak tersedia
   
   **💡 Catatan**: Jika Anda menemukan `vosk-model-en-us-0.22.zip` (tanpa "small"), 
   gunakan model tersebut. Model ini lebih besar tapi lebih akurat.
   
   **Untuk Bahasa Indonesia (jika tersedia):**
   - `vosk-model-small-id-0.22.zip` (~40MB)
   - `vosk-model-id-0.22.zip` (~1.5GB)

3. **Download file zip** ke komputer Anda

4. **Buat folder models** di project Anda (jika belum ada):
   ```bash
   mkdir models
   ```

5. **Extract file zip** ke folder `models/`:
   - **Windows**: Klik kanan → Extract All → Extract ke `models/`
   - **Linux/Mac**: 
     ```bash
     unzip vosk-model-small-en-us-0.22.zip -d models/
     ```

6. **Pastikan struktur folder** seperti ini:
   ```
   expense-tracking/
   ├── models/
   │   └── vosk-model-en-us-0.22/  (atau vosk-model-small-en-us-0.22/)
   │       ├── am/
   │       ├── graph/
   │       ├── conf/
   │       └── ...
   ```
   
   **Catatan**: Nama folder harus sesuai dengan nama file zip yang di-extract.
   Jika Anda download `vosk-model-en-us-0.22.zip`, folder hasil extract 
   akan menjadi `vosk-model-en-us-0.22/`.

### Opsi 2: Download via Command Line (Linux/Mac)

```bash
# Buat folder models
mkdir -p models
cd models

# Download model bahasa Inggris (yang tersedia)
wget https://alphacephei.com/vosk/models/vosk-model-en-us-0.22.zip

# Extract
unzip vosk-model-en-us-0.22.zip

# Hapus file zip
rm vosk-model-en-us-0.22.zip

# Kembali ke folder project
cd ..
```

### Opsi 3: Download via PowerShell (Windows)

```powershell
# Buat folder models
New-Item -ItemType Directory -Force -Path models
cd models

# Download (menggunakan Invoke-WebRequest)
Invoke-WebRequest -Uri "https://alphacephei.com/vosk/models/vosk-model-en-us-0.22.zip" -OutFile "vosk-model-en-us-0.22.zip"

# Extract (menggunakan Expand-Archive)
Expand-Archive -Path "vosk-model-en-us-0.22.zip" -DestinationPath "."

# Hapus file zip
Remove-Item "vosk-model-en-us-0.22.zip"

# Kembali ke folder project
cd ..
```

## ✅ Verifikasi Instalasi

Setelah download dan extract, pastikan:

1. Folder model ada di: `models/vosk-model-en-us-0.22/` (atau `vosk-model-small-en-us-0.22/`)
2. Di dalam folder ada subfolder: `am/`, `graph/`, `conf/`
3. Jalankan aplikasi: `python main.py`
4. Cek console, seharusnya muncul: `✅ Voice recognition model loaded`

## 🔍 Troubleshooting

**Problem: Model tidak dikenali**
- ✅ Pastikan nama folder sesuai: `vosk-model-en-us-0.22` atau `vosk-model-small-en-us-0.22` 
  (bukan `vosk-model-en-us-0.22.zip`)
- ✅ Pastikan ada subfolder `am/`, `graph/`, `conf/` di dalam folder model
- ✅ Aplikasi akan otomatis mencari model, tidak perlu set path manual

**Problem: Link download tidak bekerja**
- ✅ Coba akses dari browser langsung
- ✅ Cek koneksi internet
- ✅ Coba link alternatif dari GitHub releases
- ✅ Gunakan VPN jika website diblokir

**Problem: File corrupt setelah download**
- ✅ Download ulang file zip
- ✅ Cek ukuran file (harus ~40MB untuk model kecil)
- ✅ Coba extract dengan tool lain (WinRAR, 7-Zip)

## 💡 Tips

- **Model besar (`vosk-model-en-us-0.22.zip`, ~1.5GB)** - **YANG INI TERSEDIA** ✅
  - Lebih akurat dalam transkripsi
  - Memakan lebih banyak ruang disk
  - Waktu download lebih lama
- **Model kecil (`vosk-model-small-en-us-0.22.zip`, ~40MB)** - Mungkin tidak tersedia
  - Lebih cepat download
  - Cukup untuk penggunaan umum
- **Model bahasa Inggris** dapat mengenali kata kunci bahasa Indonesia melalui keyword matching
- Aplikasi tetap berfungsi tanpa model, hanya fitur Voice Input yang dinonaktifkan

## 📚 Link Referensi

- Website Vosk: https://alphacephei.com/vosk
- Model Downloads: https://alphacephei.com/vosk/models
- GitHub: https://github.com/alphacephei/vosk-model

