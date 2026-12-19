## Tugas Project 1 Kelompok 9
# Program Menghitung Kapasitas Jembatan

## Kamus
# kapasitas_jembatan                                        : int, menyimpan data kapasitas jembatan
# total_berat                                               : int, menghitung total berat yang ditampung jembatan
# jenis                                                     : int, menyimpan jenis kendaraan
# total_kendaraan                                           : int, menghitung total semua kendaraan yang lewat
# jumlah_kendaraan                                          : int, menghitung jumlah per jenis kendaraan yang lewat
# safety_factor                                             : float, ambang batas beban kritis sebelum struktur jembatan mengalami ambruk
# status                                                    : str, menginformasikan status akhir jembatan (ambruk atau tidak)
# nama_kendaraan                                            : list of str, nama dari jenis kendaraan yang lewat
# berat_kendaraan                                           : list of int, berat setiap kendaraan yang lewat
# i                                                         : int, indeks array nama kendaraan
# nomor                                                     : int, nomor urut kendaraan

# Deklarasi Variable
nama_kendaraan = ["Sepeda", "Motor", "Mobil", "Minibus", "Truk Kecil", "Bus", "Truk Besar"]
berat_kendaraan = [15, 120, 1000, 1500, 2000, 8000, 12000]
jumlah_kendaraan = []
safety_factor = 1.5
total_berat = 0
total_kendaraan = 0
kapasitas_jembatan = 300000

## Algoritma
print("========= Welcome to Jembatan Mandor ===========")
print(f"Perhatian! Kapasitas maksimum jembatan adalah {kapasitas_jembatan} kg\n")
print("Berikut daftar kendaraan yang dapat lewat di jembatan :")
for i in range(len(nama_kendaraan)):
        nomor = i + 1
        print(f"{nomor}. {nama_kendaraan[i]}")


# Input Jumlah Kendaraan
print("Masukkan jumlah tiap jenis kendaraan yang akan lewat:")
for i in range(len(nama_kendaraan)):
  jumlah = int(input(f"Jumlah {nama_kendaraan[i]} ({berat_kendaraan[i]} kg): "))
  while jumlah < 0: #Jumlah kendaraan tidak boleh 0
    print("Jumlah kendaraan tidak boleh negatif!")
    jumlah = int(input(f"Jumlah {nama_kendaraan[i]} ({berat_kendaraan[i]} kg):"))
  jumlah_kendaraan = jumlah_kendaraan + [jumlah]

# Menghitung total berat kendaraan
print("-"*20 + "Data Kendaraan Yang Lewat" + "-"*20 )
for i in range(len(nama_kendaraan)):
  total_berat += jumlah_kendaraan[i] * berat_kendaraan[i]
  total_kendaraan += jumlah_kendaraan[i]
  print(f"{nama_kendaraan[i]} ({berat_kendaraan[i]} kg): {jumlah_kendaraan[i]}")


# Print kondisi jembatan
if total_berat > kapasitas_jembatan * safety_factor:
  status = "JEMBATAN AMBRUK!"
elif total_berat > kapasitas_jembatan:
  status = "HATI-HATI BERAT MELEBIHI KAPASITAS JEMBATAN!"
else:
  status = "Jembatan masih dalam batas aman"

# PRINT hasil akhir
print ("-"*50)
print (f"Total kendaraan yang lewat: {total_kendaraan}")
print (f"Total berat kendaraan yang lewat: {total_berat} kg")
print (f"Status: {status}")

# kondisi jika masih aman
while status != "JEMBATAN AMBRUK!":
  lanjut = input("Apakah masih ada kendaraan yang lewat? (Ya/Tidak): ")
  if lanjut == "Tidak":
     print(f"Program selesai.")
     print(f"Total kendaraan yang lewat = {total_kendaraan}")
     print(f"Total berat kendaraan = {total_berat} kg")
     print(f"Kondisi jembatan: {status}")
     break

  elif lanjut == "Ya":
    print("Daftar kendaraan:")
    for i in range(len(nama_kendaraan)):
      nomor = i + 1
      print(f"{nomor}. {nama_kendaraan[i]}")

    # Minta masukin jenis kendaraan
    jenis = int(input("Masukkan jenis kendaraan (1-7): "))

    # Jika jenis kendaraan tidak ada di list
    if jenis < 1 or jenis > len(nama_kendaraan):
      print("Jenis kendaraan tidak tersedia!")
      continue

    # Menghitung berat baru
    total_berat = total_berat + berat_kendaraan[jenis - 1]
    total_kendaraan += 1

    # Cek total kapasitas jembatan baru
    if total_berat > kapasitas_jembatan * safety_factor:
       status = "JEMBATAN AMBRUK!"
    elif total_berat > kapasitas_jembatan:
       status = "HATI-HATI BERAT MELEBIHI KAPASITAS JEMBATAN!"
    else:
       status = "Jembatan masih dalam batas aman"

    # Print kondisi saat ini
    print(f"Kendaraan: {nama_kendaraan[jenis - 1]}")
    print(f"Berat kendaraan: {berat_kendaraan[jenis - 1]} kg")
    print(f"Total berat saat ini: {total_berat}")
    print(f"Status: {status}")


  else:
    print("Jawaban kurang sesuai! Jawab sesuai instruksi")


# Akhir
print ("-" * 50)
print ("Program selesai")
