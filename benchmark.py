import os
import time
import matplotlib.pyplot as plt

from dataset_loader import siapkan_data_uji
from lcs_algorithms import lcs_iteratif, lcs_rekursif, hitung_kemiripan


def ukur_waktu(fungsi, *args, ulang=1):
    """
    Menjalankan sebuah fungsi sebanyak 'ulang' kali,
    lalu mengembalikan (hasil_fungsi, rata_rata_waktu_dalam_milidetik).
    """
    total_detik = 0.0
    hasil = None

    for _ in range(ulang):
        mulai = time.perf_counter()      # Tekan stopwatch MULAI
        hasil = fungsi(*args)            # Jalankan algoritma
        selesai = time.perf_counter()    # Tekan stopwatch BERHENTI
        total_detik += (selesai - mulai)

    rata_rata_ms = (total_detik / ulang) * 1000.0
    return hasil, rata_rata_ms


def buat_grafik(daftar_n, waktu_iter, waktu_rek, judul, nama_file):
    """
    Menggambar grafik perbandingan running time dan menyimpannya ke folder output/.
    """
    # Pastikan folder 'output' ada; jika belum ada, otomatis dibuatkan
    os.makedirs("output", exist_ok=True)
    path_simpan = os.path.join("output", nama_file)

    plt.figure(figsize=(9, 5))

    # 1. Gambar garis Iteratif (Biru, titik bulat)
    plt.plot(
        daftar_n,
        waktu_iter,
        marker="o",
        color="blue",
        linewidth=2,
        label="Iteratif (DP Bottom-Up)",
    )

    # 2. Ambil hanya titik Rekursif yang tidak None (tidak terkena TLE)
    n_rek = [n for n, w in zip(daftar_n, waktu_rek) if w is not None]
    y_rek = [w for w in waktu_rek if w is not None]

    # Gambar garis Rekursif (Merah, titik kotak) jika ada datanya
    if len(n_rek) > 0:
        plt.plot(
            n_rek,
            y_rek,
            marker="s",
            color="red",
            linewidth=2,
            label="Rekursif (Murni)",
        )

    plt.title(judul, fontsize=12, fontweight="bold")
    plt.xlabel("Ukuran Input (n = m)")
    plt.ylabel("Waktu Eksekusi (milidetik / ms)")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend()
    plt.tight_layout()

    # PENTING: Simpan gambar DULU sebelum memanggil plt.show()!
    plt.savefig(path_simpan, dpi=150)
    print(f"\n[OK] Grafik berhasil disimpan di: {path_simpan}")
    plt.show()


def jalankan_eksperimen(adj, daftar_n, mode, judul, nama_file, batas_rekursif=13):
    print(f" {judul.upper()}")
    print(f" Mode Data: {mode} | Daftar Ukuran n: {daftar_n}")
    print(
        f"{'n (=m)':>7} | {'LCS':>5} | {'Mirip':>7} | "
        f"{'Iteratif (ms)':>15} | {'Rekursif (ms)':>15} | {'Verifikasi':>12}"
    )
    print("-" * 82)

    daftar_waktu_iter = []
    daftar_waktu_rek = []

    for n in daftar_n:
        A, B = siapkan_data_uji(adj, n, mode)
        jumlah_ulang = 5 if n <= 10 else 1

        hasil_iter, waktu_iter = ukur_waktu(lcs_iteratif, A, B, ulang=jumlah_ulang)
        daftar_waktu_iter.append(waktu_iter)

        if mode == "best" or n <= batas_rekursif:
            ulang_rek = 5 if (mode == "best" or n <= 9) else 1
            hasil_rek, waktu_rek = ukur_waktu(
                lcs_rekursif, A, B, len(A), len(B), ulang=ulang_rek
            )
            daftar_waktu_rek.append(waktu_rek)
            teks_rek = f"{waktu_rek:>15.4f}"
            status = "SAMA" if hasil_iter == hasil_rek else "BEDA"
        else:
            daftar_waktu_rek.append(None)
            teks_rek = f"{'TLE (> batas)':>15}"
            status = "SKIP REK"

        skor = hitung_kemiripan(hasil_iter, n, n)
        print(
            f"{n:>7} | {hasil_iter:>5} | {skor:>6.1f}% | "
            f"{waktu_iter:>15.4f} | {teks_rek} | {status:>12}"
        )

    print("=" * 82)

    buat_grafik(daftar_n, daftar_waktu_iter, daftar_waktu_rek, judul, nama_file)