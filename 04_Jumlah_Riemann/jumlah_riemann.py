"""
Integral Tentu sebagai Jumlah Riemann.
Rujukan: Hanifah H (2021), "Integral Tentu sebagai Jumlah Riemann dan Analisis Kesalahan
Mahasiswa dalam Menyelesaikan Soal Tes", Triadik Vol. 20 No. 2.

Jumlah Riemann: R_n = sum_{i=1}^{n} f(c_i) * dx , dx = (b-a)/n , c_i titik wakil pada [x(i-1), x(i)]
Kasus: f(x) = 4x - x^2 pada [0, 4]  (luas daerah dan volume benda putar)

Cara menjalankan:  python jumlah_riemann.py
"""
import math

KIRI, KANAN, TENGAH = 0, 1, 2
A, B = 0.0, 4.0


# ======================= BAGIAN: f(), riemann(), trapesium() =======================
# f(x) = 4x - x^2 adalah kurva parabola. riemann() membagi [A, B] menjadi n pias selebar dx,
# memilih titik wakil c (ujung kiri, ujung kanan, atau titik tengah pias), lalu menjumlahkan
# f(c) * dx. Parameter pangkat = 1 menghitung luas; pangkat = 2 dipakai untuk volume benda putar
# (rumus volume V = pi * integral f(x)^2 dx, di sini pi dikalikan belakangan).
# trapesium() sebagai pembanding: pias dihampiri trapesium, bukan persegi panjang.
def f(x):
    return 4 * x - x * x


def riemann(jenis, n, pangkat):
    dx = (B - A) / n
    jumlah = 0.0
    for i in range(1, n + 1):
        xKiri = A + (i - 1) * dx
        xKanan = A + i * dx
        if jenis == KIRI:
            c = xKiri
        elif jenis == KANAN:
            c = xKanan
        else:
            c = (xKiri + xKanan) / 2
        jumlah += f(c) ** pangkat * dx
    return jumlah


def trapesium(n):
    dx = (B - A) / n
    jumlah = (f(A) + f(B)) / 2
    for i in range(1, n):
        jumlah += f(A + i * dx)
    return jumlah * dx


# ======================= BAGIAN: Program utama =======================
# (1) Rincian n = 4 supaya bisa dicocokkan dengan hitungan manual,
# (2) konvergensi luas untuk n = 4, 16, 64, 256, 1024,
# (3) volume benda putar terhadap sumbu-x dengan titik tengah.
def main():
    eksakLuas = 32.0 / 3.0                 # integral 4x - x^2 dari 0 sampai 4
    eksakVolume = 512.0 * math.pi / 15.0   # pi * integral (4x - x^2)^2 dx

    # ----- Rincian n = 4 (partisi seragam, dx = 1) -----
    n0 = 4
    dx = (B - A) / n0
    print("RINCIAN JUMLAH RIEMANN: f(x)=4x-x^2 pada [0,4], n=%d, dx=%.2f" % (n0, dx))
    print("%2s | %6s | %6s | %7s | %8s | %8s | %8s" % ("i", "x(i-1)", "x(i)", "c tengah", "f(kiri)", "f(kanan)", "f(tengah)"))
    print("---+--------+--------+---------+----------+----------+----------")
    for i in range(1, n0 + 1):
        xa = A + (i - 1) * dx
        xb = A + i * dx
        c = (xa + xb) / 2
        print("%2d | %6.2f | %6.2f | %8.2f | %8.4f | %8.4f | %8.4f" % (i, xa, xb, c, f(xa), f(xb), f(c)))
    print("Jumlah kiri = %.4f ; kanan = %.4f ; tengah = %.4f ; eksak = %.4f"
          % (riemann(KIRI, n0, 1), riemann(KANAN, n0, 1), riemann(TENGAH, n0, 1), eksakLuas))

    # ----- Konvergensi luas -----
    print()
    print("KONVERGENSI LUAS DAERAH (nilai eksak = 10.6666667)")
    print("%6s | %11s | %11s | %11s | %11s | %10s" % ("n", "Kiri", "Kanan", "Tengah", "Trapesium", "|Gal.Tengah|"))
    print("-------+-------------+-------------+-------------+-------------+-----------")
    n = 4
    while n <= 1024:
        tengah = riemann(TENGAH, n, 1)
        print("%6d | %11.7f | %11.7f | %11.7f | %11.7f | %10.2e"
              % (n, riemann(KIRI, n, 1), riemann(KANAN, n, 1), tengah, trapesium(n), abs(tengah - eksakLuas)))
        n *= 4

    # ----- Volume benda putar -----
    print()
    print("VOLUME BENDA PUTAR (diputar terhadap sumbu-x), V = pi*sum f(c)^2 dx ; eksak = %.6f" % eksakVolume)
    print("%6s | %12s | %10s" % ("n", "V tengah", "|galat|"))
    print("-------+--------------+-----------")
    n = 4
    while n <= 1024:
        v = math.pi * riemann(TENGAH, n, 2)
        print("%6d | %12.6f | %10.2e" % (n, v, abs(v - eksakVolume)))
        n *= 4


if __name__ == "__main__":
    main()
