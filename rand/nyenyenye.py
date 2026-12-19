# Program Analisis Kapasitas dan Lendutan Jembatan Mandor

## Kamus
# Konstanta:
# KAPASITAS_JEMBATAN : int, kapasitas beban nominal jembatan (kg)
# SAFETY_FACTOR      : float, faktor ambang batas beban kritis sebelum jembatan ambruk
# E_MODULUS          : float, modulus elastisitas material jembatan (N/m^2)
# INERSIA            : float, momen inersia penampang gelagar jembatan (m^4)
# BERAT_JENIS_BETON  : float, berat jenis beton (N/m^3)
# BEBAN_ASPAL        : float, beban lapisan aspal per satuan luas (N/m^2)
# LEBAR_PENAMPANG    : float, lebar penampang balok jembatan (m)
# TEBAL_PENAMPANG    : float, tinggi/tebal penampang balok jembatan (m)
# GRAVITASI          : float, percepatan gravitasi bumi (m/s^2)
#
# Variabel:
# nama_kendaraan     : list of str, daftar nama jenis kendaraan
# berat_kendaraan    : list of int, daftar massa tiap jenis kendaraan (kg)
# jumlah_kendaraan   : list of int, jumlah kendaraan yang lewat untuk tiap jenis
# L                  : float, panjang bentang jembatan (m)
# lendutan_izin      : float, batas lendutan maksimum yang diizinkan (m)
# beban_mati_total   : float, beban mati total struktur jembatan (N)
# beban_mati_merata  : float, beban mati terdistribusi merata per meter (N/m)
# total_berat        : int, total massa seluruh kendaraan yang lewat (kg)
# total_kendaraan    : int, total unit kendaraan yang lewat
# lendutan_total     : float, lendutan total jembatan akibat beban mati & kendaraan (m)
# status             : str, status keamanan dan kelayanan jembatan


# ==================== KONSTANTA & DATA AWAL ====================
NAMA_KENDARAAN = [
    "Sepeda",
    "Motor",
    "Mobil",
    "Minibus",
    "Truk Kecil",
    "Bus",
    "Truk Besar",
]
BERAT_KENDARAAN = [15, 120, 1000, 1500, 2000, 8000, 12000]  # kg

#Konstanta
KAPASITAS_JEMBATAN = 300_000        # kg
SAFETY_FACTOR = 1.5
E_MODULUS = 200_000_000_000         # N/m^2 (200 GPa)
INERSIA = 0.0054                    # m^4 (1/12 * 0.3 * 0.6^3)
BERAT_JENIS_BETON = 24_000          # N/m^3 (asumsi awal)
BEBAN_ASPAL = 2_000                 # N/m^2 (asumsi awal)
LEBAR_PENAMPANG = 0.3               # m
TEBAL_PENAMPANG = 0.6               # m
GRAVITASI = 9.81                    # m/s^2


# ==================== DEFINISI FUNGSI ====================
def hitung_beban_mati(berat_jenis_beton, beban_aspal, panjang_bentang):
    w_beton = berat_jenis_beton * LEBAR_PENAMPANG * TEBAL_PENAMPANG * panjang_bentang
    w_aspal = beban_aspal * LEBAR_PENAMPANG * panjang_bentang
    return w_beton + w_aspal


def hitung_lendutan_mati(beban_merata, panjang_bentang, modulus_e, inersia):
    return (5 * beban_merata * (panjang_bentang ** 4)) / (384 * modulus_e * inersia)


def hitung_lendutan_kendaraan(massa_total_kg, panjang_bentang, modulus_e, inersia):
    gaya_berat_n = massa_total_kg * GRAVITASI
    return (gaya_berat_n * (panjang_bentang ** 3)) / (48 * modulus_e * inersia)


def evaluasi_status_jembatan(total_berat, kapasitas, safety_factor, lendutan_total, lendutan_izin):
    batas_ambruk = kapasitas * safety_factor

    if total_berat > batas_ambruk:
        return "JEMBATAN AMBRUK!"
    elif total_berat > kapasitas and lendutan_total > lendutan_izin:
        return "HATI-HATI BERAT MELEBIHI KAPASITAS DAN JEMBATAN TIDAK MEMENUHI SYARAT KELAYANAN!"
    elif total_berat > kapasitas:
        return "HATI-HATI BERAT MELEBIHI KAPASITAS JEMBATAN!"
    elif lendutan_total > lendutan_izin:
        return "HATI-HATI JEMBATAN TIDAK MEMENUHI SYARAT KELAYANAN!"
    else:
        return "Jembatan masih dalam batas aman"


def input_float_positif(pesan):
    nilai = float(input(pesan))
    while nilai <= 0:
        print("Nilai harus lebih besar dari 0!")
        nilai = float(input(pesan))
    return nilai


def input_int_non_negatif(pesan):
    nilai = int(input(pesan))
    while nilai < 0:
        print("Jumlah kendaraan tidak boleh negatif!")
        nilai = int(input(pesan))
    return nilai


def tampilkan_daftar_kendaraan(nama_kendaraan, berat_kendaraan):
    for i in range(len(nama_kendaraan)):
        print(f"{i + 1}. {nama_kendaraan[i]} ({berat_kendaraan[i]} kg)")


print("========= Welcome to Jembatan Mandor ===========")
print(f"Perhatian! Kapasitas maksimum jembatan adalah {KAPASITAS_JEMBATAN} kg\n")

L = input_float_positif("Masukkan nilai panjang bentang jembatan (m): ")
lendutan_izin = L / 800

beban_mati_total = hitung_beban_mati(BERAT_JENIS_BETON, BEBAN_ASPAL, L)
beban_mati_merata = beban_mati_total / L
lendutan_akibat_beban_mati = hitung_lendutan_mati(beban_mati_merata, L, E_MODULUS, INERSIA)

print("\nBerikut daftar kendaraan yang dapat lewat di jembatan:")
tampilkan_daftar_kendaraan(NAMA_KENDARAAN, BERAT_KENDARAAN)

# Input jumlah tiap jenis kendaraan
jumlah_kendaraan = [0] * len(NAMA_KENDARAAN)
print("\nMasukkan jumlah tiap jenis kendaraan yang akan lewat:")
for i in range(len(NAMA_KENDARAAN)):
    jumlah_kendaraan[i] = input_int_non_negatif(
        f"Jumlah {NAMA_KENDARAAN[i]} ({BERAT_KENDARAAN[i]} kg): "
    )

# Menghitung total kendaraan dan total berat awal
total_berat = 0
total_kendaraan = 0

print("\n" + "-" * 15 + " Data Kendaraan yang Lewat " + "-" * 15)
for i in range(len(NAMA_KENDARAAN)):
    total_berat += jumlah_kendaraan[i] * BERAT_KENDARAAN[i]
    total_kendaraan += jumlah_kendaraan[i]
    print(f"{NAMA_KENDARAAN[i]} ({BERAT_KENDARAAN[i]} kg): {jumlah_kendaraan[i]}")

# Evaluasi lendutan dan status awal jembatan
lendutan_total = lendutan_akibat_beban_mati + hitung_lendutan_kendaraan(
    total_berat, L, E_MODULUS, INERSIA
)
status = evaluasi_status_jembatan(
    total_berat, KAPASITAS_JEMBATAN, SAFETY_FACTOR, lendutan_total, lendutan_izin
)

# Cetak hasil akhir evaluasi
print("-" * 57)
print(f"Total kendaraan yang lewat      : {total_kendaraan}")
print(f"Total berat kendaraan yang lewat: {total_berat} kg")
print(f"Lendutan total jembatan         : {lendutan_total:.6f} m (Izin: {lendutan_izin:.6f} m)")
print(f"Status                          : {status}")
print("-" * 57)
print("Program selesai.")
