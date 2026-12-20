"""
Regresi Linear Sederhana: Y = a + bX
Rujukan: Madany dkk. (2022), peramalan nilai ekspor-impor Jawa Tengah.
Kasus modifikasi: nilai ekspor suatu produk (juta USD) selama 8 bulan (data ilustrasi).

============================ PENJELASAN SINGKAT PROGRAM ============================
TUJUAN   : mencari garis lurus Y = a + bX yang paling cocok dengan data (metode kuadrat
           terkecil), lalu mengukur kecocokannya (r, R^2) dan meramal bulan berikutnya.
ALUR     : 1. Data x (bulan) dan y (nilai ekspor), data ILUSTRASI buatan sendiri.
           2. Hitung jumlah-jumlah: Sum x, Sum y, Sum xy, Sum x^2, Sum y^2.
           3. Masukkan ke rumus a, b (identik dengan rumus pada jurnal rujukan).
           4. Hitung korelasi r dan determinasi R^2.
           5. Hitung nilai prediksi, residual, SSE, SST.
           6. Ramal bulan 9-11, lalu bagian VISUAL.
VISUAL   : Regresi_Visual.png : (a) diagram pencar data + garis regresi + ramalan bulan 9-11,
           (b) residual tiap titik (selisih data dan garis; makin acak makin baik).
CARA JALAN: python regresi_linear_sederhana.py   (butuh numpy dan matplotlib)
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

def main():
    # ======================= BAGIAN: data dan jumlah-jumlah =======================
    # Data bulan (x) dan nilai ekspor (y) adalah data ILUSTRASI buatan sendiri. Rumus kuadrat
    # terkecil memerlukan lima jumlah: Sum x, Sum y, Sum xy, Sum x^2, Sum y^2.
    x = [1, 2, 3, 4, 5, 6, 7, 8]                 # bulan ke-
    y = [52, 55, 61, 58, 66, 70, 69, 77]         # nilai ekspor (juta USD)
    n = len(x)

    sx = sy = sxy = sx2 = sy2 = 0.0
    print("TABEL PERHITUNGAN")
    print("%4s %8s %8s %10s %8s %10s" % ("No", "x", "y", "xy", "x^2", "y^2"))
    for i in range(n):
        xy = x[i] * y[i]
        sx += x[i]
        sy += y[i]
        sxy += xy
        sx2 += x[i] * x[i]
        sy2 += y[i] * y[i]
        print("%4d %8.0f %8.0f %10.0f %8.0f %10.0f" % (i + 1, x[i], y[i], xy, x[i] * x[i], y[i] * y[i]))
    print("%4s %8.0f %8.0f %10.0f %8.0f %10.0f" % ("Sum", sx, sy, sxy, sx2, sy2))

    # ======================= BAGIAN: koefisien a, b, korelasi r, determinasi R^2 =======================
    # b = (n.Sum xy - Sum x.Sum y) / (n.Sum x^2 - (Sum x)^2)   (kemiringan)
    # a = (Sum y.Sum x^2 - Sum x.Sum xy) / (n.Sum x^2 - (Sum x)^2)   (intersep)
    # r = (n.Sum xy - Sum x.Sum y) / akar[(n.Sum x^2 - (Sum x)^2)(n.Sum y^2 - (Sum y)^2)],  R^2 = r^2
    penyebut = n * sx2 - sx * sx
    a = (sy * sx2 - sx * sxy) / penyebut
    b = (n * sxy - sx * sy) / penyebut
    print()
    print("n.Sum x^2 - (Sum x)^2 = %.0f" % penyebut)
    print("a (intersep)  = %.4f" % a)
    print("b (kemiringan)= %.4f" % b)
    print("Model: Y = %.4f + %.4f X" % (a, b))

    r = (n * sxy - sx * sy) / math.sqrt(penyebut * (n * sy2 - sy * sy))
    r2 = r * r
    print("r  (korelasi) = %.4f" % r)
    print("R^2 (determinasi) = %.4f  (%.2f%% variasi Y dijelaskan X)" % (r2, r2 * 100))

    # ======================= BAGIAN: nilai prediksi, residual, SSE, SST =======================
    # residual e = y - y_topi. SSE = jumlah e^2 (galat yang tidak dijelaskan model),
    # SST = jumlah (y - rata-rata y)^2 (keragaman total), dan R^2 = 1 - SSE/SST.
    rataY = sy / n
    sse = sst = 0.0
    print()
    print("NILAI PREDIKSI DAN RESIDUAL")
    print("%4s %8s %10s %10s %10s" % ("x", "y", "y_topi", "residual", "res^2"))
    for i in range(n):
        yHat = a + b * x[i]
        e = y[i] - yHat
        sse += e * e
        sst += (y[i] - rataY) ** 2
        print("%4.0f %8.0f %10.4f %10.4f %10.4f" % (x[i], y[i], yHat, e, e * e))
    seReg = math.sqrt(sse / (n - 2))
    print("SSE = %.4f, SST = %.4f, R^2 = 1 - SSE/SST = %.4f" % (sse, sst, 1 - sse / sst))
    print("Galat baku estimasi (Se) = %.4f" % seReg)

    # ======================= BAGIAN: peramalan =======================
    print()
    print("PERAMALAN")
    for bulan in range(9, 12):
        print("Bulan ke-%d: Y = %.4f + %.4f(%d) = %.4f juta USD" % (bulan, a, b, bulan, a + b * bulan))

    # ======================= BAGIAN: visual =======================
    fig, ax = plt.subplots(1, 2, figsize=(14, 5))
    fig.suptitle("Regresi Linear Sederhana", fontweight="bold")
    ax[0].plot([0.5, 11.5], [a + b * 0.5, a + b * 11.5], "b-", label="garis regresi")
    for i in range(n):
        ax[0].plot([x[i], x[i]], [y[i], a + b * x[i]], color="gray", ls="--", lw=1)   # residual
    ax[0].plot(x, y, "ro", label="data")
    ax[0].plot([9, 10, 11], [a + b * t for t in (9, 10, 11)], "go", label="ramalan bulan 9-11")
    ax[0].set(title="(a) Y = %.2f + %.4f X   (R^2 = %.4f)" % (a, b, r2), xlabel="bulan ke-", ylabel="nilai ekspor (juta USD)")
    res = [y[i] - (a + b * x[i]) for i in range(n)]
    ax[1].axhline(0, color="k", lw=0.8)
    for i in range(n):
        ax[1].plot([x[i], x[i]], [0, res[i]], color="purple", ls="--", lw=1)
    ax[1].plot(x, res, "o", color="purple", label="residual")
    ax[1].set(title="(b) Residual e = y - y_topi", xlabel="bulan ke-", ylabel="residual")
    for a_ in ax:
        a_.grid(alpha=0.3)
        a_.legend()
    keluarkan(fig, "Regresi_Visual.png")


if __name__ == "__main__":
    main()
