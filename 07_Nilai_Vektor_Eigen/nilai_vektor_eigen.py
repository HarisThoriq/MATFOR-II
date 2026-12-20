"""
Nilai Eigen dan Vektor Eigen: analisis getaran gedung bertingkat terhadap gempa.
Rujukan: lihat Jurnal_Rujukan.txt di folder ini.

Model: M x'' + K x = 0  ->  (K - lambda M) v = 0, dengan lambda = omega^2 (frekuensi alami kuadrat).
Karena M diagonal, dibentuk S = M^(-1/2) K M^(-1/2) yang simetris; nilai eigen S = lambda,
dan vektor eigen asli v = M^(-1/2) y. Nilai eigen dicari dengan metode Jacobi (rotasi) buatan sendiri.

Cara menjalankan:  python nilai_vektor_eigen.py
"""
import math


def signum(x):
    return (x > 0) - (x < 0)


# ======================= BAGIAN: jacobi(), nilai dan vektor eigen matriks simetris =======================
# Metode Jacobi memutar pasangan baris/kolom (p, q) dengan sudut tertentu sehingga elemen luar diagonal
# a[p][q] menjadi nol. Rotasi diulang (sapuan) sampai matriks hampir diagonal. Elemen diagonal akhir
# adalah nilai eigen; hasil perkalian semua rotasi (matriks v) berisi vektor eigen pada kolomnya.
def jacobi(s):
    n = len(s)
    a = [list(r) for r in s]
    v = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    for sapuan in range(100):
        off = sum(a[i][j] ** 2 for i in range(n) for j in range(i + 1, n))
        if off < 1e-24:
            break                                          # sudah hampir diagonal
        for p in range(n - 1):
            for q in range(p + 1, n):
                if abs(a[p][q]) < 1e-300:
                    continue
                theta = (a[q][q] - a[p][p]) / (2.0 * a[p][q])
                t = signum(1 if theta == 0 else theta) / (abs(theta) + math.sqrt(theta * theta + 1))
                c = 1.0 / math.sqrt(t * t + 1)
                sn = t * c
                for k in range(n):                          # rotasi kolom p,q
                    akp, akq = a[k][p], a[k][q]
                    a[k][p] = c * akp - sn * akq
                    a[k][q] = sn * akp + c * akq
                for k in range(n):                          # rotasi baris p,q
                    apk, aqk = a[p][k], a[q][k]
                    a[p][k] = c * apk - sn * aqk
                    a[q][k] = sn * apk + c * aqk
                for k in range(n):                          # kumpulkan vektor eigen
                    vkp, vkq = v[k][p], v[k][q]
                    v[k][p] = c * vkp - sn * vkq
                    v[k][q] = sn * vkp + c * vkq
    nilai = [a[i][i] for i in range(n)]
    return v, nilai


def main():
    # ======================= BAGIAN: data gedung dan matriks M, K =======================
    # Massa tiap segmen (kg) dan kekakuan antar lantai (N/m). Matriks kekakuan K berpola tridiagonal
    # seperti pada jurnal: diagonal 2k (lantai teratas k), sisi -k.
    m = [3.0e8, 2.6e8, 2.2e8, 1.8e8]     # segmen 1 (bawah) ... segmen 4 (atas)
    k = 4.0e9
    n = len(m)
    kk = [[0.0] * n for _ in range(n)]
    for i in range(n):
        kk[i][i] = k if i == n - 1 else 2 * k
        if i > 0:
            kk[i][i - 1] = -k
        if i < n - 1:
            kk[i][i + 1] = -k

    print("MATRIKS MASSA M (diagonal, kg) dan KEKAKUAN K (N/m)")
    for i in range(n):
        print("".join("%10.2e" % (m[i] if i == j else 0.0) for j in range(n)) + "     |"
              + "".join("%10.2e" % kk[i][j] for j in range(n)))

    # ======================= BAGIAN: S = M^(-1/2) K M^(-1/2) dan penyelesaian eigen =======================
    # S simetris sehingga cocok untuk Jacobi. Nilai eigen S = lambda = omega^2.
    s = [[kk[i][j] / math.sqrt(m[i] * m[j]) for j in range(n)] for i in range(n)]
    y, lam = jacobi(s)
    idx = sorted(range(n), key=lambda i: lam[i])          # urut dari kecil ke besar (mode 1, 2, ...)

    print()
    print("HASIL: NILAI EIGEN, FREKUENSI ALAMI, PERIODE")
    print("%5s %14s %12s %12s %10s %s" % ("Mode", "lambda (rad^2/s^2)", "omega (rad/s)", "f (Hz)", "T (s)", "Status vs gempa 0.1-1.0 Hz"))
    mode = [[0.0] * n for _ in range(n)]                  # mode[j] = bentuk mode ke-j
    for j in range(n):
        c = idx[j]
        omega = math.sqrt(lam[c])
        f = omega / (2 * math.pi)
        status = "DALAM rentang gempa (rawan resonansi)" if 0.1 <= f <= 1.0 else "di luar rentang gempa"
        print("%5d %14.6f %12.6f %12.6f %10.4f %s" % (j + 1, lam[c], omega, f, 1 / f, status))
        # vektor eigen asli v = M^(-1/2) y, lalu normalisasi: komponen terbesar = 1
        maks = 0.0
        for i in range(n):
            mode[j][i] = y[i][c] / math.sqrt(m[i])
            if abs(mode[j][i]) > abs(maks):
                maks = mode[j][i]
        for i in range(n):
            mode[j][i] /= maks

    print()
    print("VEKTOR EIGEN (bentuk mode, dinormalkan: simpangan terbesar = 1)")
    print("%8s" % "Segmen" + "".join("%11s" % ("Mode " + str(j + 1)) for j in range(n)))
    for i in range(n):
        print("%8d" % (i + 1) + "".join("%11.5f" % mode[j][i] for j in range(n)))

    # ======================= BAGIAN: verifikasi =======================
    # Jika hasil benar, (K - lambda M) v harus mendekati nol untuk tiap mode.
    print()
    print("VERIFIKASI max|(K - lambdaM)v| (relatif terhadap |Kv|)")
    for j in range(n):
        lamJ = lam[idx[j]]
        galat = ref = 0.0
        for i in range(n):
            kv = sum(kk[i][q] * mode[j][q] for q in range(n))
            galat = max(galat, abs(kv - lamJ * m[i] * mode[j][i]))
            ref = max(ref, abs(kv))
        print("Mode %d: galat relatif = %.3e" % (j + 1, galat / ref))


if __name__ == "__main__":
    main()
