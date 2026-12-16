from dataset_loader import load_snap_dataset, siapkan_data_uji
from lcs_algorithms import lcs_iteratif, lcs_rekursif, hitung_kemiripan

# 1. Uji baca dataset Stanford SNAP
adj = load_snap_dataset("data/facebook_combined.txt")
print("Total akun terbaca:", len(adj))  # Harusnya 4039 akun

# 2. Ambil data uji kecil n = 8 (mode normal)
A, B = siapkan_data_uji(adj, n=8, mode="normal")
print("Urutan A:", A)
print("Urutan B:", B)

# 3. Bandingkan hasil keduanya (WAJIB SAMA PERSIS!)
hasil_iter = lcs_iteratif(A, B)
hasil_rek = lcs_rekursif(A, B, len(A), len(B))
skor = hitung_kemiripan(hasil_iter, len(A), len(B))

print(f"Hasil LCS Iteratif : {hasil_iter}")
print(f"Hasil LCS Rekursif : {hasil_rek}")
print(f"Skor Kemiripan     : {skor:.2f}%")