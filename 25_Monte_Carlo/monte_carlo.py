"""
Simulasi Monte Carlo (estimasi pi dan integral)
Mata kuliah : Matematika Informatika II
Cara jalan  : python monte_carlo.py

  pi  ~ 4 * (titik di dalam seperempat lingkaran) / N
  I   ~ (b - a) * (1/N) * sum f(xi), xi ~ U(a, b)
Pembangkit acak memakai generator kongruensial linear dengan seed 42
(rumus yang sama dengan java.util.Random) agar hasilnya dapat diulang.
"""
import math


# ======================= BAGIAN: Pembangkit bilangan acak =======================
# Generator kongruensial linear 48-bit: seed' = (seed * 0x5DEECE66D + 0xB) mod 2^48.
# Hasil nextDouble() berada di [0, 1).
class Acak:
    def __init__(self, seed):
        self.seed = (seed ^ 0x5DEECE66D) & ((1 << 48) - 1)

    def _next(self, bits):
        self.seed = (self.seed * 0x5DEECE66D + 0xB) & ((1 << 48) - 1)
        return self.seed >> (48 - bits)

    def nextDouble(self):
        return ((self._next(26) << 27) + self._next(27)) * (1.0 / (1 << 53))


def f(x):
    return math.sin(x)


# ======================= BAGIAN: Program utama =======================
def main():
    print("=== SIMULASI MONTE CARLO (seed = 42) ===")

    # ---- Bagian 1: estimasi pi ----
    # Titik (x,y) acak di [0,1]x[0,1]; di dalam seperempat lingkaran bila x^2 + y^2 <= 1
    print("\n[1] Estimasi pi")
    print("%-10s %-10s %-12s %-12s" % ("N", "Di dalam", "Estimasi pi", "Galat"))
    rnd = Acak(42)
    ukuran = [100, 1000, 10000, 100000, 1000000]
    dalam = 0
    total = 0
    for target in ukuran:
        while total < target:
            x = rnd.nextDouble()
            y = rnd.nextDouble()
            if x * x + y * y <= 1.0:
                dalam += 1
            total += 1
        est = 4.0 * dalam / total
        print("%-10d %-10d %-12.6f %-12.6f" % (total, dalam, est, abs(est - math.pi)))
    print("Nilai pi sebenarnya = %.6f" % math.pi)

    # ---- Bagian 2: integral dengan metode nilai rata-rata ----
    print("\n[2] Integral sin(x) pada [0, pi], nilai eksak = 2")
    print("%-10s %-12s %-12s" % ("N", "Estimasi", "Galat"))
    a, b = 0.0, math.pi
    rnd2 = Acak(42)
    jumlah = 0.0
    n = 0
    for target in ukuran:
        while n < target:
            x = a + (b - a) * rnd2.nextDouble()
            jumlah += f(x)
            n += 1
        est = (b - a) * jumlah / n
        print("%-10d %-12.6f %-12.6f" % (n, est, abs(est - 2.0)))


if __name__ == "__main__":
    main()
