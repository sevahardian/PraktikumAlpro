import datetime
import random
import string
import os

films = [
    {"judul": "Petualangan Langit", "genre": "Aksi", "rating": "SU", "durasi": 110, "jam": [("13:00"), ("16:30"), ("19:30")]},
    {"judul": "Malam Berdarah", "genre": "Horor", "rating": "D17+", "durasi": 100, "jam": [("15:00"), ("20:00")]},
    {"judul": "Cinta di Ujung Hujan", "genre": "Drama", "rating": "R13+", "durasi": 120, "jam": [("12:00"), ("17:30")]},
    {"judul": "Kota Tanpa Tidur", "genre": "Thriller", "rating": "D21+", "durasi": 130, "jam": [("21:00")]},
]

BATAS_USIA = {"SU": 0, "R13+": 13, "D17+": 17, "D21+": 21}
KAPASITAS = 30        # jumlah tiket yang tersedia per jadwal
MAKS_TIKET = 6        # maksimal tiket sekali pesan\

jadwal = []   # semua jadwal tayang
pesanan = {}  # kode booking -> data pesanan

def buat_jadwal():
    hari_ini = datetime.date.today()
    for no_film in range(len(films)):
        film = films[no_film]
        for hari in range(3):  # 3 hari ke depan
            tanggal = hari_ini + datetime.timedelta(days=hari)
            for jam in film["jam"]:
                waktu = datetime.datetime.strptime(str(tanggal) + " " + jam, "%Y-%m-%d %H:%M")

                if waktu.weekday() >= 5:
                    harga = 50000
                else:
                    harga = 35000

                jadwal.append({"film": no_film, "waktu": waktu, "harga": harga, "terjual": 0})

def minta_angka(pesan, minimal, maksimal):
    while True:
        pesan = input(pesan)
        if pesan.isdigit() and minimal <= int(pesan) <= maksimal:
            return int(pesan)
        print(f"Masukkan angka antara {minimal} dan {maksimal}!")

def tampilkan_film():
    print(f"\n{'NO':<4}{'JUDUL':<22}{'GENRE':<11}{'RATING':<8}DURASI")
    for i in range(len(films)):
        f = films[i]
        print(f"{i + 1:<4}{f['judul']:<22}{f['genre']:<11}{f['rating']:<8}{f['durasi']} menit")

def pesan_tiket():
    tampilkan_film()
    no_film = minta_angka("Pilih nomor film: ", 1, len(films)) - 1
    film = films[no_film]

    if film["rating"] != "SU":
        usia = minta_angka("Masukkan usia Anda: ", 1, 100)
        if usia < BATAS_USIA[film["rating"]]:
            print("Maaf, usia Anda belum memenuhi syarat rating film ini.")
            return

    sekarang = datetime.datetime.now()
    daftar = []
    for j in jadwal:
        if j["film"] == no_film and j["waktu"] > sekarang:
            daftar.append(j)

    if len(daftar) == 0:
        print("Tidak ada jadwal untuk film ini.")
        return

    print(f"\n{'NO':<4}{'TANGGAL':<12}{'JAM':<7}{'HARGA':<9}SISA TIKET")
    for i in range(len(daftar)):
        j = daftar[i]
        sisa = KAPASITAS - j["terjual"]
        tanggal = j["waktu"].strftime("%d-%m-%Y")
        jam = j["waktu"].strftime("%H:%M")
        print(f"{i + 1:<4}{tanggal:<12}{jam:<7}Rp{j['harga']:<7}{sisa}")

    no_jadwal = minta_angka("Pilih nomor jadwal: ", 1, len(daftar)) - 1
    j = daftar[no_jadwal]
    sisa = KAPASITAS - j["terjual"]
    if sisa == 0:
        print("Jadwal ini sudah SOLD OUT.")
        return

    maks = min(MAKS_TIKET, sisa)
    jumlah = minta_angka(f"Jumlah tiket (1-{maks}): ", 1, maks)

    pelajar = minta_angka("Pelajar/Mahasiswa? (1=Ya, 2=Tidak): ", 1, 2)

    diskon_persen = 0
    if j["waktu"].weekday() == 2:
        diskon_persen += 10
    if pelajar == 1:
        diskon_persen += 10

    subtotal = j["harga"] * jumlah
    diskon = subtotal * diskon_persen // 100
    total = subtotal - diskon
    print(f"\nTiket        : {jumlah} x Rp {j['harga']} = Rp {subtotal}")
    print(f"Diskon       : {diskon_persen}% (- Rp {diskon})")
    print(f"TOTAL        : Rp {total}")

    print("\n1. Tunai   2. Transfer Bank")
    metode = minta_angka("Pilih metode pembayaran (1-2): ", 1, 2)
    if metode == 1:
        nama_metode = "Tunai"
        while True:
            teks_uang = input("Masukkan uang tunai: Rp ")
            if teks_uang.isdigit() and int(teks_uang) >= total:
                print(f"Kembalian: Rp {int(teks_uang) - total}")
                break
            print("Uang kurang atau tidak valid, coba lagi.")
    else:
        nama_metode = "Transfer Bank"

    kode = ""
    for i in range(6):
        kode += random.choice(string.ascii_uppercase)
    j["terjual"] += jumlah
    pesanan[kode] = {"film": film["judul"], "jadwal": j, "jumlah": jumlah, "total": total, "metode": nama_metode, "status": "aktif"}

    print("\n========== E-TICKET Bioskop Sederhana ==========")
    print("Kode Booking :", kode)
    print("Film         :", film["judul"])
    print("Jadwal       :", j["waktu"].strftime("%d-%m-%Y %H:%M"))
    print("Jumlah tiket :", jumlah)
    print("Metode       :", nama_metode)
    print("Total        : Rp", total)
    print("==================================")


def lihat_pesanan():
    if len(pesanan) == 0:
        print("Belum ada pesanan.")
        return

    print(f"\n{'KODE':<8}{'FILM':<22}{'WAKTU':<14}{'TIKET':<7}{'TOTAL':<10}STATUS")
    for kode in pesanan:
        p = pesanan[kode]
        waktu = p["jadwal"]["waktu"].strftime("%d/%m %H:%M")
        print(f"{kode:<8}{p['film']:<22}{waktu:<14}{p['jumlah']:<7}{p['total']:<10}{p['status']}")

def batalkan_pesanan():
    kode = input("Masukkan kode booking: ").strip().upper()
    if kode not in pesanan:
        print("Kode booking tidak ditemukan.")
        return

    p = pesanan[kode]

    if p["status"] == "dibatalkan":
        print("Pesanan ini sudah dibatalkan sebelumnya.")
    else:
        p["status"] = "dibatalkan"
        p["jadwal"]["terjual"] -= p["jumlah"]
        print(f"Pesanan {kode} berhasil dibatalkan. {p['jumlah']} tiket dikembalikan.")

def main():
    os.system("clear")
    buat_jadwal()

    while True:
        print("\n=========== Bioskop Sederhana ===========")
        print("1. Lihat daftar film   2. Pesan tiket")
        print("3. Lihat pesanan saya  4. Batalkan pesanan")
        print("5. Keluar")

        pilihan = input("Pilih menu (1-5): ")
        if pilihan == "1":
            tampilkan_film()
        elif pilihan == "2":
            pesan_tiket()
        elif pilihan == "3":
            lihat_pesanan()
        elif pilihan == "4":
            batalkan_pesanan()
        elif pilihan == "5":
            print("Terima kasih telah menggunakan sistem pemesanan tiket Bioskop Sederhana!")
            break
        else:
            print("Pilihan tidak valid, masukkan angka 1-5.")

main()