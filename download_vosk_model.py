"""
Helper script untuk download Vosk model
Menggunakan model bahasa Inggris sebagai fallback (lebih mudah ditemukan)
"""

import os
import urllib.request
import zipfile
import shutil

def download_vosk_model(use_english=True):
    """
    Download Vosk model
    
    Args:
        use_english: Jika True, download model bahasa Inggris (lebih mudah ditemukan)
                     Jika False, coba download model bahasa Indonesia
    """
    
    # Beberapa URL alternatif untuk model bahasa Inggris (coba satu per satu)
    # Model kecil (~40MB) - lebih cepat download
    en_model_small_urls = [
        "https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.22.zip",
        "https://github.com/alphacephei/vosk-model/releases/download/vosk-model-small-en-us-0.22/vosk-model-small-en-us-0.22.zip",
    ]
    en_model_small_name = "vosk-model-small-en-us-0.22"
    
    # Model besar (~1.5GB) - lebih akurat (yang ditemukan user)
    en_model_large_urls = [
        "https://alphacephei.com/vosk/models/vosk-model-en-us-0.22.zip",
        "https://github.com/alphacephei/vosk-model/releases/download/vosk-model-en-us-0.22/vosk-model-en-us-0.22.zip",
    ]
    en_model_large_name = "vosk-model-en-us-0.22"
    
    # Default: coba model kecil dulu, lalu besar
    en_model_urls = en_model_small_urls + en_model_large_urls
    en_model_name = en_model_small_name  # Default, akan diupdate jika yang besar yang berhasil
    
    # Model bahasa Indonesia (jika tersedia)
    id_model_urls = [
        "https://alphacephei.com/vosk/models/vosk-model-small-id-0.22.zip",
        "https://github.com/alphacephei/vosk-model/releases/download/vosk-model-small-id-0.22/vosk-model-small-id-0.22.zip",
    ]
    id_model_name = "vosk-model-small-id-0.22"
    
    models_dir = "models"
    
    # Pilih model berdasarkan parameter
    if use_english:
        model_urls = en_model_urls
        model_name = en_model_name
        language = "Bahasa Inggris"
    else:
        model_urls = id_model_urls
        model_name = id_model_name
        language = "Bahasa Indonesia"
    
    print("=" * 60)
    print(f"Download Vosk Model ({language})")
    print("=" * 60)
    print()
    print("ℹ️  Catatan: Model bahasa Inggris dapat mengenali kata kunci")
    print("   dalam bahasa Indonesia melalui keyword matching.")
    print()
    
    # Create models directory
    if not os.path.exists(models_dir):
        os.makedirs(models_dir)
        print(f"✅ Folder '{models_dir}' dibuat")
    
    model_path = os.path.join(models_dir, model_name)
    
    # Check if model already exists
    if os.path.exists(model_path):
        print(f"✅ Model sudah ada di: {model_path}")
        print("   Jika ingin download ulang, hapus folder tersebut terlebih dahulu.")
        return model_path
    
    zip_path = os.path.join(models_dir, f"{model_name}.zip")
    
    # Coba download dari beberapa URL
    print(f"📥 Mencoba download model {language}...")
    print("   (Mencoba model kecil dulu, lalu model besar jika perlu)")
    print()
    
    download_success = False
    last_error = None
    actual_model_name = model_name
    
    # Coba model kecil dulu
    for i, model_url in enumerate(en_model_small_urls if use_english else model_urls, 1):
        try:
            print(f"   Mencoba model kecil ({i}/{len(en_model_small_urls if use_english else model_urls)}): {model_url}")
            temp_zip = os.path.join(models_dir, f"{en_model_small_name if use_english else model_name}.zip")
            urllib.request.urlretrieve(model_url, temp_zip)
            print(f"✅ Download berhasil!")
            zip_path = temp_zip
            actual_model_name = en_model_small_name if use_english else model_name
            download_success = True
            break
        except Exception as e:
            last_error = e
            print(f"   ❌ Gagal: {e}")
            if i < len(en_model_small_urls if use_english else model_urls):
                print(f"   Mencoba URL alternatif...")
            continue
    
    # Jika model kecil gagal dan menggunakan Inggris, coba model besar
    if not download_success and use_english:
        print()
        print("   Model kecil tidak tersedia, mencoba model besar (~1.5GB)...")
        print("   (Ini akan memakan waktu lebih lama)")
        print()
        
        for i, model_url in enumerate(en_model_large_urls, 1):
            try:
                print(f"   Mencoba model besar ({i}/{len(en_model_large_urls)}): {model_url}")
                temp_zip = os.path.join(models_dir, f"{en_model_large_name}.zip")
                urllib.request.urlretrieve(model_url, temp_zip)
                print(f"✅ Download berhasil!")
                zip_path = temp_zip
                actual_model_name = en_model_large_name
                download_success = True
                break
            except Exception as e:
                last_error = e
                print(f"   ❌ Gagal: {e}")
                if i < len(en_model_large_urls):
                    print(f"   Mencoba URL alternatif...")
                continue
    
    if not download_success:
        print()
        print("=" * 60)
        print("❌ Semua URL download gagal")
        print("=" * 60)
        print()
        print("💡 SOLUSI: Download manual diperlukan")
        print()
        print("Cara Download Manual:")
        print("1. Buka browser dan kunjungi salah satu link berikut:")
        print("   - https://alphacephei.com/vosk/models")
        print("   - https://github.com/alphacephei/vosk-model/releases")
        print()
        print("2. Cari dan download model:")
        if use_english:
            print("   ✅ vosk-model-en-us-0.22.zip (~1.5GB) - YANG INI TERSEDIA")
            print("   ⚠️  vosk-model-small-en-us-0.22.zip (~40MB) - mungkin tidak tersedia")
            print()
            print("   💡 Rekomendasi: Download vosk-model-en-us-0.22.zip")
        else:
            print("   - vosk-model-small-id-0.22.zip (jika tersedia)")
            print("   - Atau gunakan model bahasa Inggris sebagai alternatif")
        print()
        print("3. Simpan file zip di folder project ini")
        print()
        print("4. Extract file zip:")
        if use_english:
            print(f"   - Extract ke folder: {models_dir}/")
            print(f"   - Pastikan struktur: {models_dir}/vosk-model-en-us-0.22/")
        else:
            print(f"   - Extract ke folder: {models_dir}/")
            print(f"   - Pastikan struktur: {models_dir}/{model_name}/")
        print()
        print("5. Setelah extract, jalankan aplikasi lagi")
        print()
        print("⚠️  Catatan: Aplikasi tetap bisa berjalan tanpa model,")
        print("   tetapi fitur Voice Input akan dinonaktifkan.")
        return None
    
    try:
        # Extract zip
        print()
        print(f"📦 Extracting ke: {models_dir}")
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(models_dir)
        print("✅ Extract selesai")
        
        # Remove zip file
        os.remove(zip_path)
        print(f"🗑️  File zip dihapus")
        
        # Update model_path dengan nama yang sebenarnya
        model_path = os.path.join(models_dir, actual_model_name)
        
        print()
        print("=" * 60)
        print(f"✅ Model berhasil diinstall di: {model_path}")
        print("=" * 60)
        print()
        print("💡 Tips penggunaan:")
        print("   - Anda bisa berbicara dalam bahasa Indonesia atau Inggris")
        print("   - Sistem akan mengenali kata kunci seperti:")
        print("     * Nominal: 'lima puluh ribu', 'fifty thousand'")
        print("     * Kategori: 'makanan', 'food', 'belanja', 'shopping'")
        print("     * Metode: 'tunai', 'cash', 'debit', 'transfer'")
        
        return model_path
        
    except Exception as e:
        print(f"❌ Error saat extract: {e}")
        print()
        print("💡 Coba extract manual:")
        print(f"   1. Buka file: {zip_path}")
        print(f"   2. Extract semua file ke: {models_dir}/{model_name}/")
        return None

if __name__ == "__main__":
    import sys
    
    # Check command line arguments
    use_english = True  # Default to English model
    
    if len(sys.argv) > 1:
        if "--indonesian" in sys.argv or "-id" in sys.argv:
            use_english = False
        elif "--english" in sys.argv or "-en" in sys.argv:
            use_english = True
    
    download_vosk_model(use_english=use_english)

