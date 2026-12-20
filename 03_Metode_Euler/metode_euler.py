"""
Metode Euler untuk Persamaan Diferensial pada Dinamika Populasi.
Rujukan: lihat Jurnal_Rujukan.txt di folder ini.

============================ PENJELASAN SINGKAT PROGRAM ============================
TUJUAN   : menghitung pertumbuhan populasi dengan Metode Euler, lalu membandingkannya
           dengan rumus eksak untuk melihat besar galatnya.
ALUR     : (1) euler() -> menghitung langkah demi langkah dari kondisi awal P0.
           (2) main()  -> Model 1 (eksponensial), Model 2 (logistik), studi ukuran langkah dt.
           (3) bagian VISUAL di akhir main() -> menggambar grafik dan menyimpan PNG.
VISUAL   : 3 grafik dalam satu gambar (Euler_Visual.png), juga tampil di jendela bila ada layar:
           (a) Euler vs eksak model eksponensial, (b) Euler vs eksak model logistik,
           (c) galat vs ukuran langkah dt (semakin kecil dt, semakin kecil galat).
CARA JALAN: python metode_euler.py   (butuh numpy dan matplotlib)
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

# ======================= BAGIAN: euler() dan rumus eksak =======================
# Inti metode Euler: nilai berikutnya = nilai sekarang + dt x (laju perubahan di titik sekarang),
#   P(n+1) = P(n) + dt * f(t_n, P(n)).
# Artinya kurva dianggap lurus (garis singgung) selama satu langkah dt. f dikirim sebagai fungsi
# sehingga euler() bisa dipakai untuk model apa pun. Fungsi eksak dipakai untuk mengukur galat:
#   eksponensial: P(t) = P0 e^(rt)    logistik: P(t) = K / (1 + ((K-P0)/P0) e^(-rt))
def euler(f, p0, dt, banyakLangkah):
    p = [0.0] * (banyakLangkah + 1)
    p[0] = p0
    for n in range(banyakLangkah):
        p[n + 1] = p[n] + dt * f(n * dt, p[n])
    return p


def eksakEksponensial(p0, r, t):
    return p0 * math.exp(r * t)


def eksakLogistik(p0, r, k, t):
    return k / (1 + ((k - p0) / p0) * math.exp(-r * t))


# ======================= BAGIAN: main(), model eksponensial dan logistik =======================
# Model 1: dP/dt = 0,12 P dengan P0 = 200 selama 5 tahun, dibandingkan dengan eksak.
# Model 2: dP/dt = 0,3 P (1 - P/1000) selama 12 tahun, kurva S menuju daya dukung K = 1000.
def main():
    p0, r, dt = 200.0, 0.12, 1.0
    n = 5
    pe = euler(lambda t, p: r * p, p0, dt, n)
    print("MODEL 1: dP/dt = rP ; P0=%.0f, r=%.2f, dt=%.1f tahun" % (p0, r, dt))
    print("%6s | %12s | %12s | %10s | %9s" % ("Tahun", "Euler", "Eksak", "Galat", "Galat (%)"))
    print("-------+--------------+--------------+------------+----------")
    for i in range(n + 1):
        ek = eksakEksponensial(p0, r, i * dt)
        print("%6d | %12.6f | %12.6f | %10.6f | %9.4f" % (i, pe[i], ek, abs(ek - pe[i]), 100 * abs(ek - pe[i]) / ek))

    P0, R, K = 100.0, 0.3, 1000.0
    m = 12
    pl = euler(lambda t, p: R * p * (1 - p / K), P0, 1.0, m)
    print()
    print("MODEL 2: dP/dt = rP(1-P/K) ; P0=%.0f, r=%.2f, K=%.0f, dt=1 tahun" % (P0, R, K))
    print("%6s | %12s | %12s | %10s" % ("Tahun", "Euler", "Eksak", "Galat"))
    print("-------+--------------+--------------+-----------")
    for i in range(m + 1):
        ek = eksakLogistik(P0, R, K, i)
        print("%6d | %12.4f | %12.4f | %10.4f" % (i, pl[i], ek, abs(ek - pl[i])))

    # ======================= BAGIAN: pengaruh ukuran langkah dt =======================
    # dt diperkecil: galat Euler berbanding lurus dengan dt (metode orde 1).
    print()
    print("PENGARUH LANGKAH dt (Model 1, populasi pada tahun ke-5)")
    print("%8s | %12s | %12s | %10s" % ("dt", "Euler", "Eksak", "Galat"))
    print("---------+--------------+--------------+-----------")
    eksak5 = eksakEksponensial(p0, r, 5)
    for d in (1.0, 0.5, 0.25, 0.1, 0.01):
        langkah = int(round(5 / d))
        q = euler(lambda t, p: r * p, p0, d, langkah)
        print("%8.2f | %12.6f | %12.6f | %10.6f" % (d, q[langkah], eksak5, abs(eksak5 - q[langkah])))

    # ======================= BAGIAN: visual =======================
    # Tiga grafik matplotlib. Data sudah dihitung di atas; di sini hanya digambar.
    fig, ax = plt.subplots(1, 3, figsize=(17, 4.8))
    fig.suptitle("Metode Euler - dinamika populasi", fontweight="bold")
    # (a) eksponensial: Euler dt=1, Euler dt=0.25, kurva eksak halus
    tx = [i * 0.05 for i in range(101)]
    ax[0].plot(tx, [eksakEksponensial(p0, r, t) for t in tx], "k-", label="Eksak")
    ax[0].plot(range(n + 1), pe, "ro-", label="Euler dt=1")
    pq = euler(lambda t, p: r * p, p0, 0.25, 20)
    ax[0].plot([i * 0.25 for i in range(21)], pq, "b--", label="Euler dt=0.25")
    ax[0].set(title="(a) Eksponensial dP/dt = 0.12 P", xlabel="tahun (t)", ylabel="populasi P(t)")
    # (b) logistik
    lx = [i * 0.1 for i in range(121)]
    ax[1].plot(lx, [eksakLogistik(P0, R, K, t) for t in lx], "k-", label="Eksak")
    ax[1].plot(range(m + 1), pl, "o-", color="darkorange", label="Euler dt=1")
    ax[1].axhline(K, color="gray", ls="--", label="K = 1000")
    ax[1].set(title="(b) Logistik, K = 1000", xlabel="tahun (t)", ylabel="populasi P(t)")
    # (c) galat pada t = 5 untuk berbagai dt (log10)
    dts = [1.0, 0.5, 0.25, 0.1, 0.05, 0.01]
    ld, le = [], []
    for d in dts:
        lk = int(round(5 / d))
        q = euler(lambda t, p: r * p, p0, d, lk)
        ld.append(math.log10(d))
        le.append(math.log10(abs(eksak5 - q[lk])))
    ax[2].plot(ld, le, "o-", color="purple", label="Galat Euler")
    ax[2].set(title="(c) Galat vs ukuran langkah", xlabel="log10(dt)", ylabel="log10(galat pada t=5)")
    for a in ax:
        a.grid(alpha=0.3)
        a.legend()
    keluarkan(fig, "Euler_Visual.png")


if __name__ == "__main__":
    main()
