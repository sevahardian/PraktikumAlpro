import datetime
import random
import string
import os

films = [
    {"judul": "Agak Laen: Menyala Pantiku", "genre": "Komedi", "rating": "R13+", "durasi": 119, "jam": ["12:30", "15:15", "18:30", "21:00"]},
    {"judul": "Jumbo", "genre": "Animasi", "rating": "SU", "durasi": 102, "jam": ["11:30", "14:00", "16:30"]},
    {"judul": "Avengers: Doomsday", "genre": "Aksi/Sci-Fi", "rating": "R13+", "durasi": 150, "jam": ["13:00", "16:15", "19:30"]},
    {"judul": "Pengabdi Setan 2: Communion", "genre": "Horor", "rating": "D17+", "durasi": 119, "jam": ["17:00", "20:00", "22:15"]},
    {"judul": "John Wick: Chapter 4", "genre": "Thriller", "rating": "D21+", "durasi": 169, "jam": ["20:30"]},
]

BATAS_USIA = {"SU": 0, "R13+": 13, "D17+": 17, "D21+": 21}
KAPASITAS = 30        
MAKS_TIKET = 6        

jadwal = []   
pesanan = {}

def minta_angka (pesan, minimal=None, maksimal=None):
    while True:
        teks = input(pesan).strip()
        try:
            nilai = int(teks)
            if minimal is not None and nilai < minimal:
                print(f"Input minimal {minimal}.")
                continue
            if maksimal is not None and nilai > maksimal:
                print(f"Input maksimal {maksimal}.")
                continue
            return nilai
        except ValueError:
            print("Input harus berupa angka bulat.")

def buat_jadwal():
    hari_ini = datetime.date.today()
    for no_film in range(len(films)):
        film = films[no_film]
        for hari in range(5):  
            tanggal = hari_ini + datetime.timedelta(days=hari)
            for jam in film["jam"]:
                waktu = datetime.datetime.strptime(f"{tanggal} {jam}", "%Y-%m-%d %H:%M")

                if waktu.weekday() >= 5:
                    harga = 50000
                else:
                    harga = 35000

                jadwal.append({"film": no_film, "waktu": waktu, "harga": harga, "terjual": 0})

def tampilkan_film():
    print(f"\n {'NO':<4}{'JUDUL':<32}{'GENRE':<14}{'RATING':<8}DURASI")
    print("-" * 68)
    for i in range(len(films)):
        f = films[i]
        print(f"{i + 1:<4}{f['judul']:<32}{f['genre']:<14}{f['rating']:<8}{f['durasi']} menit")

def pesan_tiket():
    tampilkan_film()
    no_film = minta_angka("\n Pilih nomor film: ", 1, len(films)) - 1
    film = films[no_film]

    if film["rating"] != "SU":
        usia = minta_angka("Masukkan usia Anda: ", 0)
        if usia < BATAS_USIA[film["rating"]]:
            print(f"Maaf, usia Anda belum memenuhi syarat rating {film['rating']} (minimal {BATAS_USIA[film['rating']]} tahun).")
            return

    sekarang = datetime.datetime.now()
    daftar = []
    for j in jadwal:
        if j["film"] == no_film and j["waktu"] > sekarang:
            daftar.append(j)

    if len(daftar) == 0:
        print("Tidak ada jadwal tersedia untuk film ini.")
        return

    print(f"\n{'NO':<4}{'TANGGAL':<12}{'JAM':<7}{'HARGA':<11}SISA TIKET")
    print("-" * 45)
    for i in range(len(daftar)):
        j = daftar[i]
        sisa = KAPASITAS - j["terjual"]
        tanggal = j["waktu"].strftime("%d-%m-%Y")
        jam = j["waktu"].strftime("%H:%M")
        print(f"{i + 1:<4}{tanggal:<12}{jam:<7}Rp{j['harga']:<9}{sisa}")

    no_jadwal = minta_angka("\n Pilih nomor jadwal: ", 1, len(daftar)) - 1
    j = daftar[no_jadwal]
    sisa = KAPASITAS - j["terjual"]
    if sisa == 0:
        print("Jadwal ini sudah SOLD OUT.")
        return

    maks = min(MAKS_TIKET, sisa)
    jumlah = minta_angka(f"Jumlah tiket (1-{maks}): ", 1, maks)
    pelajar = minta_angka("Pelajar/Mahasiswa? (1=Ya, 2=Tidak): ", 1, 2)

    diskon_persen = 0
    if pelajar == 1:
        diskon_persen += 10
    if jumlah >= 4:
        diskon_persen += 5

    subtotal = j["harga"] * jumlah
    diskon = subtotal * diskon_persen // 100
    total = subtotal - diskon

    print(f"\n Tiket        : {jumlah} x Rp {j['harga']} = Rp {subtotal}")
    print(f"Diskon       : {diskon_persen}% (- Rp {diskon})")
    print(f"TOTAL        : Rp {total}")

    print("\n 1. Tunai   2. Transfer Bank")
    metode = minta_angka("Pilih metode pembayaran (1-2): ", 1, 2)
    if metode == 1:
        nama_metode = "Tunai"
        while True:
            teks_uang = input("Masukkan uang tunai: Rp ").strip()
            if teks_uang.isdigit() and int(teks_uang) >= total:
                print(f"Kembalian: Rp {int(teks_uang) - total}")
                break
            print("Uang kurang atau tidak valid, coba lagi.")
    else:
        nama_metode = "Transfer Bank (+ Biaya Admin 2500)"
        total += 2500

    kode = "".join(random.choice(string.ascii_uppercase) for _ in range(6))
    j["terjual"] += jumlah
    pesanan[kode] = {
        "film": film["judul"],
        "jadwal": j,
        "jumlah": jumlah,
        "total": total,
        "metode": nama_metode,
        "status": "aktif",
    }

    print("\n ========== E-TICKET Bioskop Sederhana ==========")
    print("Kode Booking :", kode)
    print("Film         :", film["judul"])
    print("Jadwal       :", j["waktu"].strftime("%d-%m-%Y %H:%M"))
    print("Jumlah tiket :", jumlah)
    print("Metode       :", nama_metode)
    print("Total        : Rp", total)
    print("================================================")

def lihat_pesanan():
    if len(pesanan) == 0:
        print("Belum ada pesanan.")
        return

    print(f"\n  {'KODE':<8}{'FILM':<32}{'WAKTU':<14}{'TIKET':<7}{'TOTAL':<10}STATUS")
    print("-" * 78)
    for kode in pesanan:
        p = pesanan[kode]
        waktu = p["jadwal"]["waktu"].strftime("%d/%m %H:%M")
        print(f"{kode:<8}{p['film']:<32}{waktu:<14}{p['jumlah']:<7}{p['total']:<10}{p['status']}")

def batalkan_pesanan():
    kode = input("Masukkan kode booking: ").strip().upper()
    if kode not in pesanan:
        print("Kode booking tidak ditemukan.")
        return

    p = pesanan[kode]

    if p["status"] == "dibatalkan":
        print("Pesanan ini sudah dibatalkan sebelumnya.")
    elif p["jadwal"]["waktu"] <= datetime.datetime.now():
        print("Pesanan tidak dapat dibatalkan karena jadwal tayang sudah lewat.")
    else:
        p["status"] = "dibatalkan"
        p["jadwal"]["terjual"] -= p["jumlah"]
        print(f"Pesanan {kode} berhasil dibatalkan. {p['jumlah']} tiket dikembalikan.")
        
def cari_film():
    genre = input("Masukkan genre film: ").strip().lower()
    ketemu = False
    for i in range(len(films)):
        f = films[i]
        if genre in f["genre"].lower():
            print(f"Daftar Film dengan genre {genre}:")
            print(f"{i + 1}. {f['judul']}")
            ketemu = True
    if not ketemu:
        print("Film tidak ditemukan.")
        
def laporan():
    jumlah_uang = 0
    for kode in pesanan:
        if pesanan[kode]["status"] == "aktif":
            jumlah_uang += pesanan[kode]["total"]
    print(f"\n Total pengeluaran: Rp {jumlah_uang}")

def main():
    os.system("clear")
    buat_jadwal()

    try:    
        while True:
            print("\n =========== Bioskop Sederhana ===========")
            print("1. Lihat daftar film   2. Pesan tiket")
            print("3. Lihat pesanan saya  4. Batalkan pesanan")
            print("5. Keluar")

            pilihan = input("Pilih menu (1-5): ").strip()
            if pilihan == "1":
                tampilkan_film()
            elif pilihan == "2":
                pesan_tiket()
            elif pilihan == "3":
                lihat_pesanan()
            elif pilihan == "4":
                batalkan_pesanan()
            elif pilihan == "6":
                cari_film()
            elif pilihan == "7":
                laporan()
            elif pilihan == "5":
                print("Terima kasih telah menggunakan sistem pemesanan tiket Bioskop Sederhana!")
                break
            else:
                print("Pilihan tidak valid, masukkan angka 1-5.")
    except:
        print("\n Maaf, program sedang dalam perbaikan/maintenance.")

main()