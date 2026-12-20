"""
Interpolasi Polinomial Legendre dengan Metode Newton (selisih terbagi) dan Algoritma Neville.
Rujukan: lihat Jurnal_Rujukan.txt di folder ini.

============================ PENJELASAN SINGKAT PROGRAM ============================
TUJUAN   : menghampiri fungsi (polinom Legendre) dengan polinom interpolasi yang melewati
           sejumlah titik simpul, memakai dua metode: Newton (selisih terbagi) dan Neville.
IDE      : 5 simpul menentukan tepat satu polinom derajat <= 4 yang melewati semuanya.
ALUR     : legendre() -> nilai analitik pembanding lewat rekursi tiga suku.
           selisihTerbagi() -> tabel selisih terbagi Newton, koefisien = diagonal atas.
           newton() -> evaluasi bentuk Newton dengan skema Horner (bersarang).
           neville() -> evaluasi langsung tanpa koefisien, lewat tabel rekursif.
           main() -> bandingkan nilai analitik, Newton, Neville di empat titik uji, lalu VISUAL.
VISUAL   : Interpolasi_Visual.png : (a) P5(x) asli vs interpolasi derajat 4 (menyimpang di antara
           simpul), (b) P4(x) asli yang interpolasinya tepat berimpit, (c) galat |P5 - interpolasi|
           sepanjang [-1, 1], nol tepat di simpul.
CARA JALAN: python interpolasi_polinomial.py   (butuh numpy dan matplotlib)
====================================================================================
"""
import sys
import os
import matplotlib
# Bila komputer tidak punya layar (mis. server), pakai mode tanpa jendela dan hanya simpan PNG.
if sys.platform.startswith("linux") and not os.environ.get("DISPLAY") and not os.environ.get("WAYLAND_DISPLAY"):
    matplotlib.use("Agg")
import matplotlib.pyplot as plt


def keluarkan(fig, nama):
    """Simpan gambar sebagai PNG, lalu tampilkan di jendela jika komputer punya layar."""
    fig.savefig(nama, dpi=120, bbox_inches="tight")
    print("\n[Visual] gambar disimpan: " + nama)
    if matplotlib.get_backend().lower() != "agg":
        plt.show()

# ======================= BAGIAN: legendre(), nilai analitik pembanding =======================
# Polinom Legendre dihitung dengan rekursi tiga suku (k+1)P(k+1) = (2k+1) x P(k) - k P(k-1),
# sehingga tidak perlu menulis rumus tiap derajat.
def legendre(r, x):
    if r == 0:
        return 1.0
    p0, p1 = 1.0, x
    for k in range(1, r):
        p2 = ((2 * k + 1) * x * p1 - k * p0) / (k + 1)
        p0, p1 = p1, p2
    return p1


# ======================= BAGIAN: selisihTerbagi(), koefisien Newton =======================
# Tabel selisih terbagi dibangun kolom demi kolom:
#   d[i][j] = (d[i+1][j-1] - d[i][j-1]) / (x[i+j] - x[i]).
# Koefisien bentuk Newton adalah baris pertama d[0][j] (diagonal atas tabel).
def selisihTerbagi(x, y):
    n = len(x)
    d = [[0.0] * n for _ in range(n)]
    for i in range(n):
        d[i][0] = y[i]
    for j in range(1, n):
        for i in range(n - j):
            d[i][j] = (d[i + 1][j - 1] - d[i][j - 1]) / (x[i + j] - x[i])
    return [d[0][j] for j in range(n)]


# ======================= BAGIAN: newton() dan neville() =======================
# newton() mengevaluasi P(t) = c0 + c1(t-x0) + c2(t-x0)(t-x1) + ... dengan skema Horner
# (dari suku terakhir ke depan) agar hemat perkalian. neville() menghitung nilai langsung tanpa
# koefisien lewat tabel rekursif p[i] = ((t - x[i+k]) p[i] + (x[i] - t) p[i+1]) / (x[i] - x[i+k]).
def newton(x, c, t):
    hasil = c[-1]
    for i in range(len(c) - 2, -1, -1):
        hasil = hasil * (t - x[i]) + c[i]
    return hasil


def neville(x, y, t):
    n = len(x)
    p = list(y)
    for k in range(1, n):
        for i in range(n - k):
            p[i] = ((t - x[i + k]) * p[i] + (x[i] - t) * p[i + 1]) / (x[i] - x[i + k])
    return p[0]


# ======================= BAGIAN: main(), tiga polinom dan empat titik uji =======================
# Untuk P3, P4, P5 pada 5 simpul dicetak koefisien Newton dan perbandingan nilai analitik, Newton,
# Neville di x = -0,8; -0,3; 0,2; 0,7. P3 dan P4 berderajat <= 4 sehingga hasilnya tepat; P5
# berderajat 5 sehingga ada galat pemotongan yang besar di antara simpul.
def main():
    x = [-1.0, -0.5, 0.0, 0.5, 1.0]
    tes = [-0.8, -0.3, 0.2, 0.7]

    for r in range(3, 6):
        y = [legendre(r, xi) for xi in x]
        c = selisihTerbagi(x, y)

        print("\n=== P%d(x), interpolasi derajat 4 dengan 5 simpul ===" % r)
        print("Koefisien Newton: " + "".join("%.6f " % v for v in c))
        print("    x    |  Analitik  |   Newton   |   Neville  | Gal.rel Newton (%) | Gal.rel Neville (%)")
        for t in tes:
            a, n1, n2 = legendre(r, t), newton(x, c, t), neville(x, y, t)
            print("%7.2f  | %10.6f | %10.6f | %10.6f | %18.6f | %19.6f"
                  % (t, a, n1, n2, abs((a - n1) / a) * 100, abs((a - n2) / a) * 100))
    print("\nCatatan: P3 dan P4 berderajat <= 4 sehingga interpolasi 5 simpul eksak;")
    print("P5 berderajat 5 sehingga ada galat pemotongan.")

    # ======================= BAGIAN: visual =======================
    gx = [-1 + 2.0 * i / 200 for i in range(201)]
    fig, ax = plt.subplots(1, 3, figsize=(17, 4.8))
    fig.suptitle("Interpolasi Polinomial (Newton dan Neville) pada polinomial Legendre", fontweight="bold")
    for q, r in enumerate((5, 4)):
        y = [legendre(r, xi) for xi in x]
        c = selisihTerbagi(x, y)
        asli = [legendre(r, g) for g in gx]
        hamp = [newton(x, c, g) for g in gx]
        ax[q].plot(gx, asli, "k-", label="P%d asli" % r)
        ax[q].plot(gx, hamp, "r--", label="interpolasi Newton")
        ax[q].plot(x, y, "bo", label="simpul")
        ax[q].set(title="(%s) P%d(x) asli vs interpolasi" % ("ab"[q], r), xlabel="x", ylabel="P%d(x)" % r)
        if q == 0:
            ax[2].plot(gx, [asli[i] - hamp[i] for i in range(201)], color="purple", label="galat")
            ax[2].plot(x, [0] * len(x), "bo", label="simpul (galat = 0)")
            ax[2].set(title="(c) Galat P5 - interpolasi", xlabel="x", ylabel="galat")
    for a_ in ax:
        a_.grid(alpha=0.3)
        a_.legend()
    keluarkan(fig, "Interpolasi_Visual.png")


if __name__ == "__main__":
    main()
