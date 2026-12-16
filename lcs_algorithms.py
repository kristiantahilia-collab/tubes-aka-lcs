import sys
sys.setrecursionlimit(10000)


def lcs_rekursif(A, B, n, m):
    if n == 0 or m == 0:
        return 0

    if A[n - 1] == B[m - 1]:
        return 1 + lcs_rekursif(A, B, n - 1, m - 1)

    else:
        cabang_kiri = lcs_rekursif(A, B, n - 1, m)
        cabang_kanan = lcs_rekursif(A, B, n, m - 1)
        return max(cabang_kiri, cabang_kanan)


def lcs_iteratif(A, B):
    n = len(A)
    m = len(B)

    dp = [[0] * (m + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if A[i - 1] == B[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]  
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])  

    return dp[n][m]


def hitung_kemiripan(panjang_lcs, n, m):
    panjang_min = min(n, m)
    if panjang_min == 0:
        return 0.0
    return (panjang_lcs / panjang_min) * 100.0