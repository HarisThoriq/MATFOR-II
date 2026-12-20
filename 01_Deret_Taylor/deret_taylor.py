"""
Deret Taylor untuk Persamaan Diferensial Biasa (PDB) pada Gerak Jatuh Bebas.
Rujukan: Sinaga dkk. (2024), "Analisis Numerik Gerak Jatuh Bebas: Penerapan Metode Deret Taylor dengan MATLAB".

Bagian A : Metode Deret Taylor orde 1 dan orde 2 untuk sistem x' = v, v' = g
Bagian B : Hampiran sin(x) dengan deret Taylor (Maclaurin) sampai n suku

Cara menjalankan:  python deret_taylor.py
"""
import math

G = 9.8  # percepatan gravitasi (m/s^2)


# ======================= BAGIAN: langkahTaylor() dan posisiEksak() =======================
# Deret Taylor memajukan posisi satu langkah h memakai turunan-turunan di titik sekarang:
#   x(t+h) = x + h*x' + (h^2/2!)*x'' + ...
# Untuk gerak jatuh bebas: x' = v (kecepatan), x'' = g (konstan), x''' = 0.
# Karena turunan ketiga nol, Taylor orde 2 sudah EKSAK. Orde 1 hanya memakai suku h*v.
# posisiEksak() adalah rumus fisika x(t) = v0*t + 1/2*g*t^2 sebagai pembanding galat.
def langkahTaylor(x, v, h, orde):
    xBaru = x + h * v                      # suku orde 1: h * x'
    if orde >= 2:
        xBaru += (h * h / 2.0) * G         # suku orde 2: (h^2/2!) * x''
    vBaru = v + h * G                      # v' = g, turunan lebih tinggi nol
    return xBaru, vBaru


def posisiEksak(v0, t):
    return v0 * t + 0.5 * G * t * t        # x(t) = v0.t + (1/2) g t^2


# ======================= BAGIAN: faktorial() dan taylorSin() =======================
# Deret Maclaurin (Taylor di sekitar 0) untuk sinus:
#   sin x = x - x^3/3! + x^5/5! - x^7/7! + ...  = sum_{k>=0} (-1)^k x^(2k+1) / (2k+1)!
# Semakin banyak suku (jumlahSuku), semakin kecil galatnya.
def faktorial(n):
    hasil = 1.0
    for i in range(2, n + 1):
        hasil *= i
    return hasil


def taylorSin(x, jumlahSuku):
    jumlah = 0.0
    for k in range(jumlahSuku):
        jumlah += (-1) ** k * x ** (2 * k + 1) / faktorial(2 * k + 1)
    return jumlah


# ======================= BAGIAN: Program utama, Bagian A (gerak jatuh bebas) =======================
# Benda dilempar ke bawah dengan v0 = 3 m/s, langkah h = 0,5 s selama 3 s.
# Dua perulangan Taylor (orde 1 dan orde 2) berjalan bersamaan lalu dibandingkan dengan nilai eksak.
def main():
    x0, v0, h = 0.0, 3.0, 0.5
    langkah = 6
    print("BAGIAN A: Gerak jatuh bebas dengan Deret Taylor (x0=0 m, v0=3 m/s, h=0.5 s, g=9.8)")
    print("%5s | %10s | %10s | %10s | %10s | %10s" % ("t (s)", "Eksak (m)", "Taylor-1", "Galat-1", "Taylor-2", "Galat-2"))
    print("------+------------+------------+------------+------------+-----------")
    x1, vv1, x2, vv2 = x0, v0, x0, v0
    for n in range(langkah + 1):
        t = n * h
        eksak = posisiEksak(v0, t)
        print("%5.2f | %10.4f | %10.4f | %10.4f | %10.4f | %10.4f"
              % (t, eksak, x1, abs(eksak - x1), x2, abs(eksak - x2)))
        x1, vv1 = langkahTaylor(x1, vv1, h, 1)
        x2, vv2 = langkahTaylor(x2, vv2, h, 2)

    # ======================= BAGIAN: Program utama, Bagian B (hampiran sin) =======================
    # Membandingkan hampiran sin(1,2) untuk 1 sampai 7 suku dengan nilai sebenarnya dari math.sin.
    x = 1.2
    acuan = math.sin(x)
    print()
    print("BAGIAN B: Hampiran sin(%.1f) dengan Deret Taylor, nilai sebenarnya = %.8f" % (x, acuan))
    print("%6s | %12s | %12s" % ("Suku", "Hampiran", "Galat mutlak"))
    print("-------+--------------+-------------")
    for n in range(1, 8):
        hampiran = taylorSin(x, n)
        print("%6d | %12.8f | %12.2e" % (n, hampiran, abs(acuan - hampiran)))


if __name__ == "__main__":
    main()
