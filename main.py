from dataset_loader import load_snap_dataset, siapkan_data_uji
from lcs_algorithms import lcs_iteratif, lcs_rekursif, hitung_kemiripan
from benchmark import ukur_waktu, jalankan_eksperimen


def pilih_mode():
    print("\nPilih Skenario Data:")
    print("  1. Normal  ")
    print("  2. Best Case  ")
    print("  3. Worst Case ")
    pilihan = input("Masukkan pilihan (1/2/3): ").strip()
    if pilihan == "2":
        return "best"
    elif pilihan == "3":
        return "worst"
    return "normal"


def menu_uji_satuan(adj):
    """Menu 1: Uji 1 ukuran input dengan memilih algoritma secara manual."""
    print("\nUJI SATUAN")
    print("Pilih Algoritma:")
    print("  1. Iteratif")
    print("  2. Rekursif")
    print("  3. Bandingkan Keduanya")
    pilih_algo = input("Pilihan algoritma (1/2/3): ").strip()

    if pilih_algo not in ("1", "2", "3"):
        print("Pilihan algoritma tidak valid.")
        return

    mode = pilih_mode()

    try:
        n = int(input("\nMasukkan ukuran input n (panjang urutan A dan B): "))
        if n <= 0:
            print("Ukuran input harus lebih dari 0.")
            return
    except ValueError:
        print("Masukkan angka bulat yang valid.")
        return

    if pilih_algo in ("2", "3") and mode != "best" and n > 13:
        konfirmasi = input(
            f"[PERINGATAN] Rekursif pada mode '{mode}' dengan n={n} bisa sangat lama.\n"
            "Tetap jalankan Rekursif? (y/n): "
        ).strip().lower()
        if konfirmasi != "y":
            print("Pengujian dibatalkan demi keamanan waktu demo.")
            return

    A, B = siapkan_data_uji(adj, n, mode)

    print("\n" + "-" * 55)
    print(f"Hasil Uji | Mode: {mode} | Ukuran n = m = {n}")
    if n <= 15:
        print(f"Urutan Akun A : {A}")
        print(f"Urutan Akun B : {B}")
    print("-" * 55)

    if pilih_algo in ("1", "3"):
        hasil_iter, waktu_iter = ukur_waktu(lcs_iteratif, A, B)
        skor = hitung_kemiripan(hasil_iter, n, n)
        print(f"[Iteratif] Panjang LCS : {hasil_iter} | Kemiripan : {skor:.2f}%")
        print(f"[Iteratif] Waktu       : {waktu_iter:.4f} ms")

    if pilih_algo in ("2", "3"):
        hasil_rek, waktu_rek = ukur_waktu(lcs_rekursif, A, B, len(A), len(B))
        skor = hitung_kemiripan(hasil_rek, n, n)
        print(f"[Rekursif] Panjang LCS : {hasil_rek} | Kemiripan : {skor:.2f}%")
        print(f"[Rekursif] Waktu       : {waktu_rek:.4f} ms")

    if pilih_algo in ("1", "2", "3"):
        status_bot = "TERINDIKASI BOT (Pola Sangat Mirip)" if skor >= 80.0 else "NORMAL (Pola Berbeda)"
        print(f"Analisis Perilaku      : {status_bot}")
    print("-" * 55)


def menu_eksperimen_kustom(adj):
    print("\nEKSPERIMEN KUSTOM + GRAFIK")
    mode = pilih_mode()
    teks_n = input("Masukkan daftar ukuran n: ")

    try:
        daftar_n = []
        potongan = teks_n.split(",")        
        for x in potongan:                  
            if x.strip():                  
             angka = int(x.strip())    
             daftar_n.append(angka)    
        if not daftar_n or any(x <= 0 for x in daftar_n):
            print("Semua ukuran n harus angka bulat positif.")
            return
    except ValueError:
        print("Format salah. Pastikan hanya angka dipisah koma.")
        return

    jalankan_eksperimen(
        adj,
        daftar_n=daftar_n,
        mode=mode,
        judul=f"Perbandingan LCS Iteratif vs Rekursif (Kustom - {mode.title()})",
        nama_file=f"grafik_kustom_{mode}.png",
    )


def main():
    path_data = "data/facebook_combined.txt"
    print("Memuat dataset Stanford SNAP Facebook Ego Network")
    try:
        adj = load_snap_dataset(path_data)
        print(f"Berhasil memuat {len(adj)} akun dari '{path_data}'.")
    except FileNotFoundError:
        print(f"ERROR, File '{path_data}' tidak ditemukan")
        print("Pastikan kamu sudah mengunduh dan mengekstrak 'facebook_combined.txt' ke folder data")
        return

    while True:
        print(" TUGAS BESAR AKA — ANALISIS LCS ITERATIF VS REKURSIF")
        print(" Studi Kasus: Deteksi Kemiripan Pola Akun (Stanford SNAP)")
        print(" 1. Uji Satuan (Pilih Algoritma & Ukuran Input Sendiri)")
        print(" 2. Eksperimen 1: Data Asli SNAP (Normal) + Grafik")
        print(" 3. Eksperimen 2: Skenario Terburuk (Worst Case)       + Grafik")
        print(" 4. Eksperimen 3: Skenario Terbaik (Best Case)         + Grafik")
        print(" 5. Eksperimen 4: Skalabilitas Input Besar (Iteratif)  + Grafik")
        print(" 6. Eksperimen Kustom (Tentukan Daftar Ukuran n)       + Grafik")
        print(" 0. Keluar")

        pilihan = input("Pilih menu (0-6): ").strip()

        if pilihan == "1":
            menu_uji_satuan(adj)
        elif pilihan == "2":
            jalankan_eksperimen(
                adj,
                daftar_n=[2, 4, 6, 8, 10, 11, 12, 13],
                mode="normal",
                judul="Eksperimen 1: LCS Iteratif vs Rekursif (Data Asli SNAP)",
                nama_file="grafik_1_normal_snap.png",
            )
        elif pilihan == "3":
            jalankan_eksperimen(
                adj,
                daftar_n=[2, 4, 6, 8, 10, 11, 12, 13],
                mode="worst",
                judul="Eksperimen 2: LCS Iteratif vs Rekursif (Worst Case - 0% Mirip)",
                nama_file="grafik_2_worst_case.png",
            )
        elif pilihan == "4":
            jalankan_eksperimen(
                adj,
                daftar_n=[10, 50, 100, 200, 400, 600, 800, 1000],
                mode="best",
                judul="Eksperimen 3: LCS Iteratif vs Rekursif (Best Case - 100% Bot Kembar)",
                nama_file="grafik_3_best_case.png",
            )
        elif pilihan == "5":
            jalankan_eksperimen(
                adj,
                daftar_n=[100, 300, 600, 1000, 1500, 2000],
                mode="normal",
                judul="Eksperimen 4: LCS Iteratif (Input Besar)",
                nama_file="grafik_4_inputBesar_iteratif.png",
            )
        elif pilihan == "6":
            menu_eksperimen_kustom(adj)
        elif pilihan == "0":
            print("Terima kasih! Program selesai.")
            break
        else:
            print("Pilihan tidak tersedia. Silakan masukkan angka 0 sampai 6.")


if __name__ == "__main__":
    main()