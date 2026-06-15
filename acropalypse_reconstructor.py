import os
import tempfile
from acropalypse import Acropalypse

stripper = Acropalypse()
tempdir = tempfile.gettempdir()

# Konfigurasi berdasarkan file yang ada di direktori kamu
TARGET_IMAGE = "nama_file.png"

# Kita coba tebakan umum: Windows 11 Snipping Tool (1920x1080, Alpha=True)
# Jika gagal/corrupt, ganti dimensinya ke resolusi monitor/HP asal gambar itu diambil
ORIGINAL_WIDTH = 1920
ORIGINAL_HEIGHT = 1080
HAS_ALPHA = True  

print(f"[*] Mengecek file: {TARGET_IMAGE}")
is_vulnerable = stripper.detect_png(TARGET_IMAGE)

if is_vulnerable == True:
    print("[+] File rentan (ditemukan data tersembunyi)! Merekonstruksi...")
    try:
        stripper.reconstruct_image(TARGET_IMAGE, ORIGINAL_WIDTH, ORIGINAL_HEIGHT, HAS_ALPHA)
        
        # Pindahkan hasil akhir dari folder tmp ke folder saat ini
        temp_output = os.path.join(tempdir, 'restored.png')
        final_output = "hasil_restored.png"
        
        if os.path.exists(temp_output):
            os.rename(temp_output, final_output)
            print(f"[+] SUKSES! Gambar hasil rekoveri disimpan sebagai: {final_output}")
        else:
            print("[-] Proses selesai, tetapi file di folder temp tidak ditemukan.")
    except Exception as e:
        print(f"[-] Gagal rekonstruksi: {e}")
else:
    print(f"[-] Gambar tidak rentan atau terjadi kesalahan: {is_vulnerable}")
