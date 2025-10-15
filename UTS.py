import datetime

data_surat_masuk = []

PROGRAM_STUDI_FT = [
    "Teknik Sipil", "Arsitektur", "Teknik Pertambangan",
    "Teknik Kimia", "Teknik Lingkungan", "Teknik Mesin",
    "Teknologi Informasi", "S2 Magister Teknik Sipil",
    "S2 Magister Teknik Kimia", "Program Profesi Insinyur",
    "Rekayasa Geologi", "Rekayasa Elektro", "Teknik CEK"
]


def validasi_tanggal(tanggal_str):
    try:
        datetime.datetime.strptime(tanggal_str, '%d/%m/%Y')
        return True
    except ValueError:
        return False

def tambah_surat_masuk():
    print("\n" + "="*40)
    print("      FORM PENGIRIMAN SURAT MASUK")
    print("="*40)
    
    print("Masuk sebagai: PENGIRIM")
    
    print("\n--- Data Pengirim ---")
    nama_pengirim = input("Nama Pengirim: ")
    email_pengirim = input("Email Pengirim: ")
    instansi_pengirim = input("Instansi Pengirim (Program Studi/Yang lain:): ")
    
    print("\n--- Tujuan Surat (Program Studi di FT ULM) ---")
    for i, prodi in enumerate(PROGRAM_STUDI_FT):
        print(f"{i+1}. {prodi}")
        
    while True:
        pilihan_prodi = input("Pilih nomor Program Studi Tujuan: ")
        try:
            pilihan_index = int(pilihan_prodi) - 1
            if 0 <= pilihan_index < len(PROGRAM_STUDI_FT):
                program_studi_tujuan = PROGRAM_STUDI_FT[pilihan_index]
                break
            else:
                print("Nomor Program Studi tidak valid. Silakan coba lagi.")
        except ValueError:
            print("Input tidak valid. Masukkan nomor Program Studi.")

    print("\n--- Detail Surat ---")
    no_surat = input("Nomor Surat: ")
    
    while True:
        tgl_surat = input("Tanggal Surat (dd/mm/yyyy): ")
        if validasi_tanggal(tgl_surat):
            break
        else:
            print("Format tanggal salah. Gunakan format dd/mm/yyyy.")
            
    perihal_surat = input("Perihal Surat: ")
    
    sifat_surat_pilihan = ["Penting", "Rahasia", "Segera", "Biasa"]
    print("\nSifat Surat:")
    for i, sifat in enumerate(sifat_surat_pilihan):
        print(f"{i+1}. {sifat}")
    
    while True:
        pilihan_sifat = input("Pilih nomor Sifat Surat: ")
        try:
            pilihan_index = int(pilihan_sifat) - 1
            if 0 <= pilihan_index < len(sifat_surat_pilihan):
                sifat_surat = sifat_surat_pilihan[pilihan_index]
                break
            else:
                print("Nomor sifat surat tidak valid.")
        except ValueError:
            print("Input tidak valid. Masukkan nomor.")

    tujuan_surat = input("Tujuan Surat (Jabatan/Unit): ")
    
    klasifikasi_pilihan = ["Undangan", "Non Undangan"]
    print("\nKlasifikasi Surat:")
    for i, klasifikasi in enumerate(klasifikasi_pilihan):
        print(f"{i+1}. {klasifikasi}")
    
    while True:
        pilihan_klasifikasi = input("Pilih nomor Klasifikasi Surat: ")
        try:
            pilihan_index = int(pilihan_klasifikasi) - 1
            if 0 <= pilihan_index < len(klasifikasi_pilihan):
                klasifikasi_surat = klasifikasi_pilihan[pilihan_index]
                break
            else:
                print("Nomor klasifikasi tidak valid.")
        except ValueError:
            print("Input tidak valid. Masukkan nomor.")

    scan_surat = input("Link/Nama File Scan Surat (PDF/JPG): ")

    while True:
        batas_waktu = input("Batas waktu respon surat (dd/mm/yyyy, kosongkan jika tidak ada): ")
        if not batas_waktu or validasi_tanggal(batas_waktu):
            break
        else:
            print("Format tanggal salah. Gunakan format dd/mm/yyyy.")
            
    keterangan = input("Keterangan Tambahan: ")

    surat_baru = {
        "status": "MASUK", 
        "waktu_submit": datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
        "pengirim": {
            "nama": nama_pengirim,
            "email": email_pengirim,
            "instansi": instansi_pengirim
        },
        "tujuan_prodi": program_studi_tujuan,
        "detail_surat": {
            "no_surat": no_surat,
            "tgl_surat": tgl_surat,
            "perihal": perihal_surat,
            "sifat": sifat_surat,
            "tujuan_detail": tujuan_surat,
            "klasifikasi": klasifikasi_surat,
            "scan_link": scan_surat,
            "batas_waktu_respon": batas_waktu if batas_waktu else "-",
            "keterangan": keterangan
        }
    }
    
    data_surat_masuk.append(surat_baru)
    
    print("\n" + "="*40)
    print("✅ SURAT BERHASIL DIKIRIM KE KOTAK POS FT ULM!")
    print(f"Nomor Arsip Sementara: {len(data_surat_masuk)}")
    print("Surat Anda akan segera diproses.")
    print("="*40)

def tampilkan_data_surat():
    print("\n" + "="*50)
    print("           DAFTAR SURAT MASUK (ADMIN VIEW)")
    print("="*50)
    
    if not data_surat_masuk:
        print("Belum ada surat masuk.")
        return

    for i, surat in enumerate(data_surat_masuk):
        print("-" * 50)
        print(f"[{i+1}] ARSIP SEMENTARA (SUBMIT: {surat['waktu_submit']})")
        print(f"Status: {surat['status']}")
        print(f"Tujuan Prodi: {surat['tujuan_prodi']}")
        print(f"Pengirim: {surat['pengirim']['nama']} ({surat['pengirim']['instansi']})")
        print(f"No. Surat: {surat['detail_surat']['no_surat']}")
        print(f"Perihal: {surat['detail_surat']['perihal']}")
        print(f"Sifat: {surat['detail_surat']['sifat']}")
        print(f"Batas Respon: {surat['detail_surat']['batas_waktu_respon']}")
        print(f"Link Scan: {surat['detail_surat']['scan_link']}")
    

def menu_utama():
    while True:
        print("\n" + "="*40)
        print("   LAYANAN KOTAK POS FT ULM 📬")
        print("="*40)
        print("1. Kirim Surat Masuk (Pengirim)")
        print("2. Tampilkan Data Surat (Simulasi Admin)")
        print("3. Keluar")
        
        pilihan = input("Masukkan pilihan Anda (1/2/3): ")
        
        if pilihan == '1':
            tambah_surat_masuk()
        elif pilihan == '2':
            tampilkan_data_surat()
        elif pilihan == '3':
            print("Terima kasih. Program selesai.")
            break
        else:
            print("Pilihan tidak valid. Silakan coba lagi.")

if __name__ == "__main__":
    menu_utama()