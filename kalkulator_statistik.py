def input_angka():
    """Meminta input daftar angka dari pengguna dan mengkonversinya menjadi list."""
    while True:
        try:
            input_str = input("Masukkan daftar angka (pisahkan dengan koma): ").strip()
            list_angka = [float(item.strip()) for item in input_str.split(',') if item.strip()]
            
            if not list_angka:
                print("⚠️ Daftar angka tidak boleh kosong. Silakan coba lagi.")
                continue
            
            return list_angka
        except ValueError:
            print("⚠️ Input tidak valid. Pastikan semua item adalah angka yang dipisahkan oleh koma.")

def hitung_statistik(data):
    """Menghitung statistik dasar dari list angka yang diberikan."""
    
    total_sum = sum(data)
    jumlah_data = len(data)
    rata_rata = total_sum / jumlah_data
    maksimum = max(data)
    minimum = min(data)
    
    genap = 0
    ganjil = 0
    
    for angka in data:
        if angka == int(angka):
            if int(angka) % 2 == 0:
                genap += 1
            else:
                ganjil += 1

    return {
        'rata_rata': rata_rata,
        'maksimum': maksimum,
        'minimum': minimum,
        'banyaknya_angka': jumlah_data,
        'angka_genap': genap,
        'angka_ganjil': ganjil
    }

def tampilkan_hasil(statistik):
    """Menampilkan hasil perhitungan statistik dengan format yang diminta."""
    print("")
    print(f"Rata-rata: {statistik['rata_rata']:.1f}")
    print(f"Maksimum: {statistik['maksimum']:.0f}")
    print(f"Minimum: {statistik['minimum']:.0f}")
    print(f"Jumlah angka: {statistik['banyaknya_angka']}")
    print(f"Angka genap: {statistik['angka_genap']}")
    print(f"Angka ganjil: {statistik['angka_ganjil']}")

def main_statistik():
    print("--- Kalkulator Statistik Sederhana ---")
    data_angka = input_angka()
    hasil_statistik = hitung_statistik(data_angka)
    tampilkan_hasil(hasil_statistik)

if __name__ == "__main__":
    main_statistik()
