"""
Singular Value Decomposition (SVD): A = U S V^T, diterapkan pada patch citra grayscale 5x4.
Rujukan: lihat Jurnal_Rujukan.txt di folder ini.

SVD dihitung dengan metode one-sided Jacobi buatan sendiri: pasangan kolom A diputar sampai
semua kolom saling tegak lurus; panjang kolom = nilai singular, kolom yang dinormalkan = U,
hasil kumpulan rotasi = V.

Cara menjalankan:  python singular_value_decomposition.py
"""
import math


def signum(x):
    return (x > 0) - (x < 0)


def cetak(judul, a):
    print(judul)
    for r in a:
        print("".join("%9.4f" % v for v in r))


def main():
    # Patch citra grayscale 5x4 (nilai 0-255) sebagai matriks A
    A = [[52, 55, 61, 66],
         [70, 61, 64, 73],
         [63, 59, 55, 90],
         [85, 104, 94, 60],
         [120, 130, 125, 70]]
    m, n = len(A), len(A[0])

    # ======================= BAGIAN: one-sided Jacobi =======================
    # Untuk tiap pasangan kolom (p, q) dihitung alpha = |kolom p|^2, beta = |kolom q|^2, gamma = hasil
    # kali titik. Jika gamma tidak nol, kedua kolom diputar dengan sudut yang membuat gamma menjadi nol.
    # Sapuan diulang sampai semua pasangan hampir ortogonal. V merekam rotasi yang sama.
    W = [list(map(float, r)) for r in A]                 # akan menjadi U*S
    V = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]

    for sweep in range(60):
        off = 0.0
        for p in range(n - 1):
            for q in range(p + 1, n):
                alpha = sum(W[i][p] * W[i][p] for i in range(m))
                beta = sum(W[i][q] * W[i][q] for i in range(m))
                gamma = sum(W[i][p] * W[i][q] for i in range(m))
                off = max(off, abs(gamma) / math.sqrt(alpha * beta))
                if abs(gamma) < 1e-14:
                    continue
                zeta = (beta - alpha) / (2 * gamma)
                t = signum(zeta) / (abs(zeta) + math.sqrt(1 + zeta * zeta))
                if zeta == 0:
                    t = 1
                c = 1 / math.sqrt(1 + t * t)
                s = c * t
                for i in range(m):
                    wp, wq = W[i][p], W[i][q]
                    W[i][p] = c * wp - s * wq
                    W[i][q] = s * wp + c * wq
                for i in range(n):
                    vp, vq = V[i][p], V[i][q]
                    V[i][p] = c * vp - s * vq
                    V[i][q] = s * vp + c * vq
        if off < 1e-13:
            break

    # ======================= BAGIAN: nilai singular, U, dan pengurutan =======================
    # Nilai singular = norma kolom W; U = kolom W dibagi normanya. Lalu diurutkan dari terbesar.
    sigma = [0.0] * n
    U = [[0.0] * n for _ in range(m)]
    for j in range(n):
        s = sum(W[i][j] ** 2 for i in range(m))
        sigma[j] = math.sqrt(s)
        for i in range(m):
            U[i][j] = W[i][j] / sigma[j]
    for a in range(n - 1):
        for b in range(a + 1, n):
            if sigma[b] > sigma[a]:
                sigma[a], sigma[b] = sigma[b], sigma[a]
                for i in range(m):
                    U[i][a], U[i][b] = U[i][b], U[i][a]
                for i in range(n):
                    V[i][a], V[i][b] = V[i][b], V[i][a]

    print("=== Nilai singular ===")
    total = sum(s * s for s in sigma)
    kum = 0.0
    for i in range(n):
        kum += sigma[i] * sigma[i]
        print("sigma_%d = %10.4f   energi kumulatif = %6.2f%%" % (i + 1, sigma[i], 100 * kum / total))
    cetak("\nMatriks U (5x4):", U)
    cetak("\nMatriks V (4x4):", V)

    # ======================= BAGIAN: aproksimasi rank-k =======================
    # A_k = jumlah sigma_i * u_i * v_i^T untuk i = 1..k. Galat Frobenius menurun saat k naik;
    # data yang disimpan k(m+n+1) dibanding m*n menunjukkan manfaat kompresi.
    print("\n=== Aproksimasi rank-k ===")
    for k in range(1, n + 1):
        Ak = [[0.0] * n for _ in range(m)]
        for r in range(k):
            for i in range(m):
                for j in range(n):
                    Ak[i][j] += sigma[r] * U[i][r] * V[j][r]
        err = sum((A[i][j] - Ak[i][j]) ** 2 for i in range(m) for j in range(n))
        simpan = k * (m + n + 1)
        print("k=%d  galat Frobenius = %8.4f  data disimpan = %d (asli %d)" % (k, math.sqrt(err), simpan, m * n))
        if k == 2:
            cetak("Rekonstruksi rank-2:", Ak)


if __name__ == "__main__":
    main()
