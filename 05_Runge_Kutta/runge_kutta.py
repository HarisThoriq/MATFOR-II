"""
Metode Runge-Kutta Orde 4 (RK4) untuk simulasi lintasan peluru di medan gravitasi bumi.
Rujukan: Saragih dkk. (2024), "Implementasi Metode Runge-Kutta dalam Simulasi Lintasan Peluru
pada Medan Gravitasi Bumi", Bilangan Vol. 2 No. 5.

============================ PENJELASAN SINGKAT PROGRAM ============================
TUJUAN   : menyimulasikan lintasan peluru (gerak parabola) dengan Runge-Kutta orde 4,
           tanpa dan dengan hambatan udara, lalu membandingkan dengan rumus analitik.
MODEL    : keadaan s = [x, y, vx, vy]; sistem persamaan diferensial
           x' = vx,  y' = vy,  vx' = -k|v|vx,  vy' = -g - k|v|vy   (k = 0 berarti tanpa hambatan).
IDE RK4  : alih-alih satu kemiringan seperti Euler, RK4 memakai rata-rata berbobot EMPAT
           kemiringan (k1 di awal, k2 dan k3 di tengah, k4 di akhir langkah):
           s(n+1) = s(n) + h/6 (k1 + 2 k2 + 2 k3 + k4).   Galat per langkah ~ h^5.
ALUR     : turunan() -> ruas kanan sistem. langkahRK4() -> satu langkah RK4.
           simulasi() -> ulangi sampai menyentuh tanah, lalu interpolasi untuk titik jatuh.
           main() -> tabel 9 skenario vs rumus analitik, lintasan dengan hambatan, lalu VISUAL.
VISUAL   : RungeKutta_Visual.png : (a) lintasan v0=25 m/s untuk sudut 30, 45, 60 derajat,
           (b) lintasan 45 derajat tanpa dan dengan hambatan udara (jarak berkurang).
CARA JALAN: python runge_kutta.py   (butuh numpy dan matplotlib)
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
G = 9.81


# ======================= BAGIAN: turunan() dan tambah(), ruas kanan sistem PDB =======================
# Sistem: x' = vx, y' = vy, vx' = -k|v|vx, vy' = -g - k|v|vy.
# Bila k = 0 tidak ada hambatan udara (gerak parabola murni). tambah() menghitung s + faktor*d.
def turunan(s, k):
    v = math.hypot(s[2], s[3])
    return [s[2], s[3], -k * v * s[2], -G - k * v * s[3]]


def tambah(s, d, faktor):
    return [s[i] + faktor * d[i] for i in range(4)]


# ======================= BAGIAN: langkahRK4(), satu langkah Runge-Kutta orde 4 =======================
# k1 = kemiringan di awal langkah; k2 dan k3 = kemiringan di titik tengah (memakai k1 lalu k2);
# k4 = kemiringan di akhir langkah. Keadaan baru = s + h/6 (k1 + 2 k2 + 2 k3 + k4).
# Bobot 1-2-2-1 membuat galat per langkah hanya orde h^5 (Euler: h^2).
def langkahRK4(s, h, k):
    k1 = turunan(s, k)
    k2 = turunan(tambah(s, k1, h / 2), k)
    k3 = turunan(tambah(s, k2, h / 2), k)
    k4 = turunan(tambah(s, k3, h), k)
    return [s[i] + h / 6.0 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) for i in range(4)]


# ======================= BAGIAN: simulasi() dan lintasan() =======================
# simulasi() mengulang langkahRK4 sampai y < 0, lalu interpolasi linear untuk titik jatuh yang tepat
# (jarak, tinggi maksimum, waktu tempuh). lintasan() mirip tetapi menyimpan seluruh titik untuk digambar.
def simulasi(v0, sudutDerajat, k, h):
    th = math.radians(sudutDerajat)
    s = [0.0, 0.0, v0 * math.cos(th), v0 * math.sin(th)]
    t, tinggiMaks = 0.0, 0.0
    while True:
        baru = langkahRK4(s, h, k)
        if baru[1] < 0:                       # melewati tanah: interpolasi linear
            f = s[1] / (s[1] - baru[1])
            return [s[0] + f * (baru[0] - s[0]), tinggiMaks, t + f * h]
        s = baru
        t += h
        tinggiMaks = max(tinggiMaks, s[1])


def lintasan(v0, sudutDerajat, k, h):
    th = math.radians(sudutDerajat)
    s = [0.0, 0.0, v0 * math.cos(th), v0 * math.sin(th)]
    xs, ys = [s[0]], [s[1]]
    while True:
        baru = langkahRK4(s, h, k)
        if baru[1] < 0:
            xs.append(baru[0])
            ys.append(0.0)
            break
        s = baru
        xs.append(s[0])
        ys.append(s[1])
    return xs, ys


# ======================= BAGIAN: main(), 9 skenario dan hambatan udara =======================
# Sembilan kombinasi v0 (15, 25, 35 m/s) dan sudut (30, 45, 60 derajat) dibandingkan dengan rumus
# analitik R = v0^2 sin 2t / g. Lalu lintasan 45 derajat dengan hambatan k = 0,02 ditabelkan.
def main():
    h = 0.01
    kecepatan = [15, 25, 35]
    sudut = [30, 45, 60]
    print("SIMULASI RK4 TANPA HAMBATAN UDARA (g=%.2f, h=%.2f s)" % (G, h))
    print("%5s | %5s | %10s | %10s | %9s | %9s | %8s | %8s"
          % ("v0", "sudut", "Jarak RK4", "Jarak eksak", "Tinggi RK4", "Tinggi eks", "Waktu RK4", "Wkt eks"))
    print("------+-------+------------+-------------+------------+------------+-----------+---------")
    for v0 in kecepatan:
        for a in sudut:
            r = simulasi(v0, a, 0.0, h)
            rad = math.radians(a)
            jarakE = v0 * v0 * math.sin(2 * rad) / G
            tinggiE = v0 * v0 * math.sin(rad) ** 2 / (2 * G)
            waktuE = 2 * v0 * math.sin(rad) / G
            print("%5.0f | %5.0f | %10.4f | %11.4f | %10.4f | %10.4f | %9.4f | %8.4f"
                  % (v0, a, r[0], jarakE, r[1], tinggiE, r[2], waktuE))

    k = 0.02
    print()
    print("LINTASAN v0=25 m/s, sudut 45 derajat: tanpa hambatan vs hambatan udara (k=%.2f)" % k)
    print("%6s | %9s | %9s | %9s | %9s" % ("t (s)", "x (k=0)", "y (k=0)", "x (k=.02)", "y (k=.02)"))
    print("-------+-----------+-----------+-----------+----------")
    th = math.radians(45)
    s0 = [0.0, 0.0, 25 * math.cos(th), 25 * math.sin(th)]
    s1 = list(s0)
    for n in range(301):
        if n % 50 == 0 and s0[1] >= 0 and s1[1] >= 0:
            print("%6.2f | %9.4f | %9.4f | %9.4f | %9.4f" % (n * h, s0[0], s0[1], s1[0], s1[1]))
        s0 = langkahRK4(s0, h, 0.0)
        s1 = langkahRK4(s1, h, k)
    tanpa = simulasi(25, 45, 0.0, h)
    dengan = simulasi(25, 45, k, h)
    print("Jarak total: tanpa hambatan = %.4f m ; dengan hambatan = %.4f m (berkurang %.2f%%)"
          % (tanpa[0], dengan[0], 100 * (tanpa[0] - dengan[0]) / tanpa[0]))

    # ======================= BAGIAN: visual =======================
    fig, ax = plt.subplots(1, 2, figsize=(14, 5))
    fig.suptitle("Lintasan Peluru dengan Runge-Kutta Orde 4", fontweight="bold")
    for a, w in ((30, "tab:blue"), (45, "tab:red"), (60, "tab:green")):
        xs, ys = lintasan(25, a, 0.0, h)
        ax[0].plot(xs, ys, color=w, label="%d derajat" % a)
    ax[0].set(title="(a) v0 = 25 m/s, tanpa hambatan udara", xlabel="jarak x (m)", ylabel="tinggi y (m)")
    xs, ys = lintasan(25, 45, 0.0, h)
    xh, yh = lintasan(25, 45, k, h)
    ax[1].plot(xs, ys, color="tab:red", label="tanpa hambatan")
    ax[1].plot(xh, yh, color="purple", label="dengan hambatan")
    ax[1].axvline(tanpa[0], color="tab:red", ls="--", lw=1)
    ax[1].axvline(dengan[0], color="purple", ls="--", lw=1)
    ax[1].set(title="(b) 45 derajat: hambatan udara k = 0.02", xlabel="jarak x (m)", ylabel="tinggi y (m)")
    for a_ in ax:
        a_.grid(alpha=0.3)
        a_.legend()
    keluarkan(fig, "RungeKutta_Visual.png")


if __name__ == "__main__":
    main()
