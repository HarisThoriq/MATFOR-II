"""
Metode Newton-Raphson untuk mencari akar persamaan.
Rujukan: lihat Jurnal_Rujukan.txt di folder ini.

============================ PENJELASAN SINGKAT PROGRAM ============================
TUJUAN   : mencari akar persamaan f(x) = 0 dengan Newton-Raphson, yaitu titik x yang
           membuat f(x) bernilai nol, memakai garis singgung kurva.
IDE      : dari tebakan x_n, tarik garis singgung kurva di titik itu. Titik potong garis
           singgung dengan sumbu-x adalah tebakan berikutnya:  x(n+1) = x(n) - f(x(n)) / f'(x(n)).
ALUR     : (1) f() dan turunan() -> fungsi dan turunannya (turunan dihitung manual: 3x^2 - 2).
           (2) cari() -> perulangan Newton, mencetak tabel tiap iterasi, berhenti bila selisih < toleransi.
           (3) main()  -> Kasus 1 x^3-2x-5 dan Kasus 2 akar kuadrat 2, lalu bagian VISUAL.
VISUAL   : Newton_Visual.png : (a) kurva f(x) dengan garis singgung tiap iterasi, (b) galat tiap
           iterasi pada skala log (turun sangat cepat = konvergensi kuadratik).
CARA JALAN: python newton_raphson.py   (butuh numpy dan matplotlib)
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

# ======================= BAGIAN: f() dan turunan() =======================
# Fungsi kasus 1: f(x) = x^3 - 2x - 5 (persamaan klasik Newton).
# Turunannya f'(x) = 3x^2 - 2, diturunkan dengan tangan. Newton-Raphson memerlukan turunan ini.
def f(x):
    return x * x * x - 2 * x - 5


def turunan(x):
    return 3 * x * x - 2


# ======================= BAGIAN: cari(), perulangan Newton-Raphson =======================
# Tiap iterasi: hitung f(x) dan f'(x), cek f'(x) tidak nol, lalu
#   x_baru = x - f(x)/f'(x)   (titik potong garis singgung dengan sumbu-x).
# Berhenti jika |x_baru - x| < toleransi atau iterasi maksimum tercapai. Tabel tiap iterasi dicetak.
def cari(nama, fn, dfn, x0, toleransi, maksIter):
    print("=== " + nama + " ===")
    print("%-5s %-14s %-14s %-14s %-14s %-12s" % ("n", "x_n", "f(x_n)", "f'(x_n)", "x_(n+1)", "|x_(n+1)-x_n|"))
    x = x0
    for n in range(maksIter):
        fx = fn(x)
        dfx = dfn(x)
        if abs(dfx) < 1e-14:
            print("Turunan hampir nol, iterasi dihentikan.")
            break
        xBaru = x - fx / dfx          # RUMUS INTI Newton-Raphson
        galat = abs(xBaru - x)
        print("%-5d %-14.8f %-14.8f %-14.8f %-14.8f %-12.3e" % (n, x, fx, dfx, xBaru, galat))
        x = xBaru
        if galat < toleransi:
            break
    print("Akar hampiran = %.10f\n" % x)
    return x


# ======================= BAGIAN: main(), dua kasus =======================
# Kasus 1: x0 = 2 menuju akar 2,0945514815. Kasus 2: x^2 - 2 = 0 dari x0 = 1 menghasilkan akar 2.
def main():
    akar = cari("Kasus 1: f(x) = x^3 - 2x - 5, x0 = 2", f, turunan, 2.0, 1e-10, 20)
    print("Pemeriksaan f(akar) = %.3e\n" % f(akar))

    cari("Kasus 2: menghitung akar 2 dengan f(x) = x^2 - 2, x0 = 1",
         lambda x: x * x - 2, lambda x: 2 * x, 1.0, 1e-10, 20)
    print("Pembanding math.sqrt(2) = " + repr(math.sqrt(2)))

    # ======================= BAGIAN: visual =======================
    # Jejak iterasi kasus 1 dihitung ulang supaya garis singgungnya bisa digambar.
    jejak = [2.0]
    for _ in range(5):
        jejak.append(jejak[-1] - f(jejak[-1]) / turunan(jejak[-1]))
    fig, ax = plt.subplots(1, 2, figsize=(13, 5))
    fig.suptitle("Metode Newton-Raphson", fontweight="bold")
    # (a) kurva dizoom ke dekat akar agar garis singgung terlihat
    gx = [1.95 + i * 0.003 for i in range(101)]
    ax[0].plot(gx, [f(x) for x in gx], "b-", label="f(x)")
    ax[0].axhline(0, color="k", lw=0.8)
    for i, w in enumerate(["red", "darkorange", "green"]):
        ax[0].plot([jejak[i], jejak[i + 1]], [f(jejak[i]), 0], "--", color=w, label="singgung ke-%d" % (i + 1))
        ax[0].plot(jejak[i], f(jejak[i]), "o", color=w)
        ax[0].annotate("x%d" % i, (jejak[i], f(jejak[i])), textcoords="offset points", xytext=(4, 4))
    akar_hampiran = jejak[5]
    ax[0].plot(akar_hampiran, 0, "go", label="akar 2.0945515")
    ax[0].set(title="(a) f(x) = x^3 - 2x - 5 dan garis singgung", xlabel="x", ylabel="f(x)", xlim=(1.95, 2.25), ylim=(-1.5, 2.2))
    # (b) galat tiap iterasi (log10) untuk dua kasus
    er = [math.log10(max(abs(jejak[i] - akar_hampiran), 1e-16)) for i in range(5)]
    x2 = [1.0]
    for _ in range(5):
        x2.append(x2[-1] - (x2[-1] ** 2 - 2) / (2 * x2[-1]))
    er2 = [math.log10(max(abs(x2[i] - math.sqrt(2)), 1e-16)) for i in range(5)]
    ax[1].plot(range(5), er, "ro-", label="x^3-2x-5")
    ax[1].plot(range(5), er2, "bo-", label="akar 2")
    ax[1].set(title="(b) Galat tiap iterasi (log10)", xlabel="iterasi n", ylabel="log10 |x_n - akar|")
    for a in ax:
        a.grid(alpha=0.3)
        a.legend()
    keluarkan(fig, "Newton_Visual.png")


if __name__ == "__main__":
    main()
