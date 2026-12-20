"""
Integrasi Numerik: Aturan Simpson 1/3 (dibandingkan dengan Trapesium).
Rujukan: lihat Jurnal_Rujukan.txt di folder ini.

============================ PENJELASAN SINGKAT PROGRAM ============================
TUJUAN   : menghitung integral tentu secara numerik (hampiran luas di bawah kurva).
IDE      : Trapesium memakai garis lurus pada tiap pias; Simpson 1/3 memakai PARABOLA yang
           melewati tiga titik berurutan, sehingga jauh lebih akurat.
RUMUS    : Simpson 1/3 gabungan: I = h/3 [ f0 + 4(f1+f3+...) + 2(f2+f4+...) + fn ],  n genap.
ALUR     : (1) trapesium() dan simpson() -> dua rumus gabungan. (2) main() -> rincian n = 4
           (dihitung manual), tabel galat n = 2..64, kasus kedua integral e^x, lalu VISUAL.
VISUAL   : Simpson_Visual.png : (a) kurva sin x dengan potongan parabola Simpson (n = 4),
           (b) galat Simpson vs Trapesium untuk berbagai n (skala log).
CARA JALAN: python simpson_satu_per_tiga.py   (butuh numpy dan matplotlib)
====================================================================================
"""
import math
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

# ======================= BAGIAN: f(), trapesium(), simpson() =======================
# f(x) = sin x. trapesium(): h/2 [f0 + 2(f1+...+f(n-1)) + fn], garis lurus tiap pias, galat orde h^2.
# simpson(): n harus genap. Titik indeks ganjil berbobot 4, indeks genap (kecuali ujung) berbobot 2,
# ujung berbobot 1, lalu dikali h/3. Tiap dua pias dihampiri satu parabola sehingga galat orde h^4.
def f(x):
    return math.sin(x)


def trapesium(fn, a, b, n):
    h = (b - a) / n
    jumlah = fn(a) + fn(b)
    for i in range(1, n):
        jumlah += 2 * fn(a + i * h)
    return h / 2 * jumlah


def simpson(fn, a, b, n):
    if n % 2 != 0:
        raise ValueError("n harus genap")
    h = (b - a) / n
    jumlah = fn(a) + fn(b)
    for i in range(1, n):
        koef = 4 if i % 2 == 1 else 2     # titik ganjil berbobot 4, titik genap berbobot 2
        jumlah += koef * fn(a + i * h)
    return h / 3 * jumlah


# ======================= BAGIAN: main(), n = 4 manual, tabel galat, e^x, dan visual =======================
# Rincian n = 4 dicetak supaya bisa dicocokkan dengan hitungan manual (Simpson 2,004560 vs
# trapesium 1,896119 vs eksak 2). Tabel n = 2..64 menunjukkan galat Simpson turun sekitar 16 kali
# setiap n digandakan. Kasus kedua: integral e^x dari 0 sampai 1.
def main():
    a, b, eksak = 0.0, math.pi, 2.0

    n = 4
    h = (b - a) / n
    print("=== Rincian Simpson 1/3 untuk n = 4, h = pi/4 = " + "%.6f" % h + " ===")
    print("%-3s %-10s %-10s %-6s %-10s" % ("i", "x_i", "f(x_i)", "koef", "koef*f"))
    total = 0.0
    for i in range(n + 1):
        x = a + i * h
        koef = 1 if (i == 0 or i == n) else (4 if i % 2 == 1 else 2)
        total += koef * f(x)
        print("%-3d %-10.6f %-10.6f %-6d %-10.6f" % (i, x, f(x), koef, koef * f(x)))
    print("Jumlah koef*f = %.6f -> I = h/3 * jumlah = %.6f\n" % (total, h / 3 * total))

    print("Nilai eksak = %.6f" % eksak)
    print("%-5s %-12s %-12s %-12s %-12s" % ("n", "Trapesium", "galat Trap.", "Simpson1/3", "galat Simp."))
    k = 2
    while k <= 64:
        t = trapesium(f, a, b, k)
        s = simpson(f, a, b, k)
        print("%-5d %-12.8f %-12.2e %-12.8f %-12.2e" % (k, t, abs(eksak - t), s, abs(eksak - s)))
        k *= 2

    eksak2 = math.e - 1
    print("\n=== Kasus 2: integral e^x dari 0 sampai 1, eksak = " + "%.8f" % eksak2 + " ===")
    s2 = simpson(math.exp, 0, 1, 10)
    t2 = trapesium(math.exp, 0, 1, 10)
    print("Simpson n=10   : %.8f (galat %.2e)" % (s2, abs(eksak2 - s2)))
    print("Trapesium n=10 : %.8f (galat %.2e)" % (t2, abs(eksak2 - t2)))

    # ---- visual ----
    nn = 4
    hh = (b - a) / nn
    fig, ax = plt.subplots(1, 2, figsize=(13, 5))
    fig.suptitle("Integrasi Numerik Simpson 1/3", fontweight="bold")
    kx = [a + (b - a) * i / 200 for i in range(201)]
    ax[0].plot(kx, [f(x) for x in kx], "k-", label="f(x) = sin x")
    for k2, w in enumerate(["tab:blue", "tab:orange"]):
        x0 = a + 2 * k2 * hh
        x1, x2 = x0 + hh, x0 + 2 * hh
        px = [x0 + (x2 - x0) * i / 40 for i in range(41)]
        # polinom Lagrange derajat 2 melalui tiga titik (x0,f0), (x1,f1), (x2,f2)
        py = [f(x0) * (x - x1) * (x - x2) / ((x0 - x1) * (x0 - x2))
              + f(x1) * (x - x0) * (x - x2) / ((x1 - x0) * (x1 - x2))
              + f(x2) * (x - x0) * (x - x1) / ((x2 - x0) * (x2 - x1)) for x in px]
        ax[0].fill_between(px, py, alpha=0.3, color=w)
        ax[0].plot(px, py, "--", color=w, label="parabola %d" % (k2 + 1))
    xs = [a + i * hh for i in range(nn + 1)]
    ax[0].plot(xs, [f(x) for x in xs], "ro", label="titik x0..x4")
    ax[0].set(title="(a) sin x dan parabola Simpson (n = 4)", xlabel="x", ylabel="f(x)")
    ns = [2, 4, 8, 16, 32, 64]
    ax[1].plot([math.log10(v) for v in ns], [math.log10(abs(eksak - trapesium(f, a, b, v))) for v in ns], "ro-", label="Trapesium")
    ax[1].plot([math.log10(v) for v in ns],
               [math.log10(max(abs(eksak - simpson(f, a, b, v)), 1e-16)) for v in ns], "bo-", label="Simpson 1/3")
    ax[1].set(title="(b) Galat vs jumlah pias n", xlabel="log10(n)", ylabel="log10(galat)")
    for a_ in ax:
        a_.grid(alpha=0.3)
        a_.legend()
    keluarkan(fig, "Simpson_Visual.png")


if __name__ == "__main__":
    main()
