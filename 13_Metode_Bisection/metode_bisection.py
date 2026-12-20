"""
Metode Bisection (Bagi Dua) untuk mencari akar persamaan.
Rujukan: lihat Jurnal_Rujukan.txt di folder ini.

============================ PENJELASAN SINGKAT PROGRAM ============================
TUJUAN   : mencari akar f(x) = 0 dengan membagi dua selang [a, b] berulang kali.
SYARAT   : f(a) dan f(b) berlawanan tanda (f(a)*f(b) < 0). Menurut teorema nilai antara,
           pasti ada akar di dalam selang.
IDE      : ambil titik tengah c = (a+b)/2. Jika f(a)*f(c) < 0 akar ada di [a, c] (b diganti c),
           jika tidak akar ada di [c, b] (a diganti c). Selang menyusut separuh tiap iterasi.
ALUR     : (1) bisection() -> cek syarat, hitung jumlah iterasi minimum n >= log2((b-a)/tol),
               lalu perulangan while sampai (b-a)/2 <= tol.   (2) main() -> dua kasus, lalu VISUAL.
VISUAL   : Bisection_Visual.png : (a) kurva f(x) beserta titik tengah c1, c2, ... yang makin dekat
           ke akar, (b) lebar selang vs iterasi pada skala log (turun tepat separuh).
CARA JALAN: python metode_bisection.py   (butuh numpy dan matplotlib)
====================================================================================
"""
import math
from decimal import Decimal, ROUND_HALF_UP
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

# ======================= BAGIAN: bisection(), metode bagi dua =======================
# Syarat f(a)*f(b) < 0 dicek dahulu. Jumlah iterasi minimum n >= log2((b - a)/tol) dihitung di awal.
# Dalam perulangan: c = (a + b)/2; jika f(a)*f(c) < 0 maka b = c, selain itu a = c.
# Berhenti jika (b - a)/2 <= toleransi; kolom (b-a)/2 tiap iterasi dicetak sehingga terlihat
# selang menyusut separuh.
def format_java(x):
    """Menampilkan toleransi seperti 1.0E-6 (sama dengan keluaran lama program)."""
    m, e = ("%.1E" % x).split("E")
    return "%sE%d" % (m, int(e))


def bulat(x, d):
    """Membulatkan 'setengah naik' (2.1015625 -> 2.101563) seperti hitungan tangan.
    Fungsi % bawaan Python membulatkan genap (2.101562), sehingga angka di tabel bisa
    berbeda satu digit terakhir dari hitungan manual."""
    return str(Decimal(x).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))


def bisection(nama, f, a, b, tol):
    print("=== " + nama + " ===")
    if f(a) * f(b) >= 0:
        print("Syarat f(a)*f(b) < 0 tidak terpenuhi.")
        return
    nMin = int(math.ceil(math.log((b - a) / tol) / math.log(2)))
    print("Perkiraan iterasi minimum untuk toleransi " + format_java(tol) + " : " + str(nMin))
    print("%-4s %-11s %-11s %-11s %-12s %-12s %-10s" % ("n", "a", "b", "c", "f(a)", "f(c)", "(b-a)/2"))
    n = 0
    while (b - a) / 2 > tol:
        c = (a + b) / 2             # titik tengah selang saat ini
        fa, fc = f(a), f(c)
        n += 1
        print("%-4d %-11s %-11s %-11s %-12.6f %-12.6f %-10s" % (n, bulat(a, 6), bulat(b, 6), bulat(c, 6), fa, fc, bulat((b - a) / 2, 6)))
        if fa * fc < 0:
            b = c                   # akar di [a, c]
        else:
            a = c                   # akar di [c, b]
    c = (a + b) / 2
    print("Akar hampiran = %.6f setelah %d iterasi, f(akar) = %.3e\n" % (c, n, f(c)))


# ======================= BAGIAN: main(), dua kasus dan visual =======================
# Kasus 1: x^3 - 2x - 5 pada [2, 3]. Kasus 2: titik setimbang e^(-x) = x pada [0, 1].
def main():
    fk = lambda x: x * x * x - 2 * x - 5
    bisection("Kasus 1: f(x) = x^3 - 2x - 5 pada [2, 3]", fk, 2, 3, 1e-6)
    bisection("Kasus 2: f(x) = e^(-x) - x pada [0, 1]", lambda x: math.exp(-x) - x, 0, 1, 1e-6)

    # Visual: hitung ulang titik tengah tiap iterasi kasus 1 untuk digambar.
    cs, lebar = [], []
    lo, hi = 2.0, 3.0
    while (hi - lo) / 2 > 1e-6:
        mid = (lo + hi) / 2
        cs.append(mid)
        lebar.append(hi - lo)
        if fk(lo) * fk(mid) < 0:
            hi = mid
        else:
            lo = mid
    fig, ax = plt.subplots(1, 2, figsize=(13, 5))
    fig.suptitle("Metode Bisection (Bagi Dua)", fontweight="bold")
    gx = [2 + i * 0.01 for i in range(101)]
    ax[0].plot(gx, [fk(x) for x in gx], "b-", label="f(x)")
    ax[0].axhline(0, color="k", lw=0.8)
    ax[0].plot(cs[:6], [fk(c) for c in cs[:6]], "ro", label="titik tengah c1..c6")
    for i in range(3):
        ax[0].annotate("c%d" % (i + 1), (cs[i], fk(cs[i])), textcoords="offset points", xytext=(5, 5))
    ax[0].set(title="(a) f(x) = x^3 - 2x - 5 pada [2, 3]", xlabel="x", ylabel="f(x)")
    ax[1].plot(range(1, len(lebar) + 1), [math.log10(w) for w in lebar], "o-", color="purple", label="lebar selang")
    ax[1].set(title="(b) Lebar selang tiap iterasi", xlabel="iterasi n", ylabel="log10 (b - a)")
    for a_ in ax:
        a_.grid(alpha=0.3)
        a_.legend()
    keluarkan(fig, "Bisection_Visual.png")


if __name__ == "__main__":
    main()
