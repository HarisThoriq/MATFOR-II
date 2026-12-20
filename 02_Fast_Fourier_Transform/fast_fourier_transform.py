"""
Fast Fourier Transform (FFT) untuk menyelesaikan Persamaan Difusi Panas Satu Dimensi.
Rujukan: lihat Jurnal_Rujukan.txt di folder ini.

============================ PENJELASAN SINGKAT PROGRAM ============================
TUJUAN   : menyelesaikan persamaan difusi panas 1-D  u_t = alpha u_xx  (batang sepanjang L = 1,
           ujung-ujung dijaga bersuhu 0) dengan FFT, lalu membandingkan dengan solusi analitik.
IDE      : FFT mengubah suhu awal dari "domain ruang" ke "domain frekuensi" (gelombang sinus
           dengan bilangan gelombang k). Di domain frekuensi, difusi hanya berarti tiap
           gelombang diredam faktor exp(-alpha * lambda_k^2 * t); gelombang rapat (k besar)
           padam lebih cepat. Setelah itu IFFT mengembalikan ke domain ruang.
ALUR     : fft()           -> Cooley-Tukey radix-2 iteratif: permutasi bit-reversal lalu tahap
                              butterfly; inverse = True memakai sudut berlawanan dan membagi N.
           dftLangsung()   -> DFT O(N^2) hanya untuk memvalidasi hasil FFT.
           selesaikanPanas() -> perluasan ganjil, FFT, redaman spektral, IFFT.
           analitikA/B()   -> solusi eksak sebagai pembanding (MAE dan MSE).
           main()          -> validasi, Kasus A, Kasus B, pengaruh N, lalu bagian VISUAL.
VISUAL   : FFT_Visual.png  : (a) profil suhu u(x,t) pada beberapa waktu (garis = FFT, titik = analitik),
           (b) spektrum amplitudo hasil FFT (puncak di k=1 dan k=3 sesuai sin(pi x) dan sin(3 pi x)),
           (c) galat MAE vs jumlah titik N.
           FFT_Heatmap.png : peta warna suhu u(x,t), sumbu-x = posisi, sumbu-y = waktu.
CARA JALAN: python fast_fourier_transform.py   (butuh numpy dan matplotlib)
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
L = 1.0
ALPHA = 0.1


# ======================= BAGIAN: fft(), Cooley-Tukey radix-2 iteratif =======================
# Tahap 1 (bit-reversal) menyusun ulang data supaya penggabungan bisa dilakukan di tempat.
# Tahap 2 (butterfly) menggabungkan DFT kecil menjadi besar: untuk tiap pasangan (a, b) dihitung
# v = W * x[b], lalu x[b] = x[a] - v dan x[a] = x[a] + v, dengan W = e^(-+2 pi i / len) yang diputar
# tiap iterasi. Bila inverse = True, tanda sudut dibalik dan hasil dibagi N.
# Kompleksitas O(N log N), jauh lebih cepat daripada DFT langsung O(N^2). re dan im adalah bagian
# riil dan imajiner data (diubah di tempat). Panjang data harus pangkat 2.
def fft(re, im, inverse):
    n = len(re)
    # 1) permutasi bit-reversal
    j = 0
    for i in range(1, n):
        bit = n >> 1
        while j & bit:
            j ^= bit
            bit >>= 1
        j ^= bit
        if i < j:
            re[i], re[j] = re[j], re[i]
            im[i], im[j] = im[j], im[i]
    # 2) tahap butterfly: gabungkan DFT kecil (panjang len/2) menjadi DFT yang lebih besar (panjang len)
    panjang = 2
    while panjang <= n:
        sudut = 2 * math.pi / panjang * (1 if inverse else -1)
        wr, wi = math.cos(sudut), math.sin(sudut)
        for i in range(0, n, panjang):
            cr, ci = 1.0, 0.0
            for j in range(panjang // 2):
                a = i + j
                b = i + j + panjang // 2
                vr = re[b] * cr - im[b] * ci
                vi = re[b] * ci + im[b] * cr
                re[b] = re[a] - vr
                im[b] = im[a] - vi
                re[a] = re[a] + vr
                im[a] = im[a] + vi
                cr, ci = cr * wr - ci * wi, cr * wi + ci * wr
        panjang <<= 1
    if inverse:
        for i in range(n):
            re[i] /= n
            im[i] /= n


# ======================= BAGIAN: dftLangsung(), pembanding kebenaran FFT =======================
# Rumus DFT dihitung apa adanya dengan dua perulangan bersarang. Gunanya hanya untuk memeriksa bahwa
# hasil fft() benar: selisih maksimumnya dicetak pada bagian VALIDASI (sangat kecil, sekitar 1e-13).
def dftLangsung(x):
    n = len(x)
    re = [0.0] * n
    im = [0.0] * n
    for k in range(n):
        for j in range(n):
            sdt = 2 * math.pi * j * k / n
            re[k] += x[j] * math.cos(sdt)
            im[k] -= x[j] * math.sin(sdt)
    return re, im


# ======================= BAGIAN: selesaikanPanas(), inti penyelesaian PDE =======================
# Langkah: (1) isi data x_j = f(jL/N) dan perluasan ganjil re[M-j] = -re[j] sehingga domain menjadi
# periodik berukuran M = 2N (syarat batas u = 0 terpenuhi); (2) FFT ke domain frekuensi;
# (3) tiap bilangan gelombang kk dikali faktor exp(-alpha (pi kk / L)^2 t), gelombang rapat padam
# lebih cepat; (4) IFFT kembali ke domain ruang; (5) paksa ujung u[0] = u[N] = 0.
def selesaikanPanas(f, N, t):
    M = 2 * N
    re = [0.0] * M
    im = [0.0] * M
    for j in range(1, N):
        re[j] = f(j * L / N)
        re[M - j] = -re[j]                         # perluasan ganjil
    fft(re, im, False)                             # ke domain frekuensi
    for k in range(M):
        kk = k if k <= M // 2 else k - M           # bilangan gelombang bertanda
        lam = math.pi * kk / L                     # 2*pi*kk/(2L)
        faktor = math.exp(-ALPHA * lam * lam * t)
        re[k] *= faktor
        im[k] *= faktor
    fft(re, im, True)                              # kembali ke domain ruang
    u = re[:N + 1]
    u[0] = 0.0                                     # syarat batas Dirichlet
    u[N] = 0.0
    return u


# ======================= BAGIAN: solusi analitik pembanding =======================
# Kasus A memiliki solusi eksak sederhana (dua gelombang sinus yang diredam).
# Kasus B memakai deret Fourier sinus (suku ganjil) sebanyak 100 suku.
# Keduanya dipakai untuk menghitung galat MAE dan MSE.
def analitikA(x, t):
    return (math.sin(math.pi * x) * math.exp(-ALPHA * math.pi * math.pi * t)
            + 0.5 * math.sin(3 * math.pi * x) * math.exp(-ALPHA * 9 * math.pi * math.pi * t))


def analitikB(x, t):
    s = 0.0
    for n in range(1, 200, 2):
        cn = 8.0 / (n * math.pi) ** 3
        s += cn * math.sin(n * math.pi * x) * math.exp(-ALPHA * n * n * math.pi * math.pi * t)
    return s


# Skala warna peta panas: 0 = biru (dingin) ... 1 = merah (panas)
def warnaSuhu(v):
    import colorsys
    return colorsys.hsv_to_rgb((1 - v) * 0.66, 0.9, 0.95)


# ======================= BAGIAN: main(), validasi, Kasus A, Kasus B, pengaruh N =======================
# main() mencetak empat bagian hasil: validasi FFT terhadap DFT, tabel Kasus A (u FFT vs u analitik),
# tabel MAE/MSE Kasus B pada beberapa waktu, dan pengaruh jumlah titik N terhadap galat.
def main():
    # ---- 0. Validasi FFT terhadap DFT langsung ----
    uji = [math.sin(2 * i) + 0.3 * i for i in range(16)]
    re = list(uji)
    im = [0.0] * 16
    fft(re, im, False)
    ref = dftLangsung(uji)
    maks = 0.0
    for k in range(16):
        maks = max(maks, abs(re[k] - ref[0][k]), abs(im[k] - ref[1][k]))
    print("VALIDASI: selisih maksimum FFT vs DFT langsung (N=16) = %.3e\n" % maks)

    # ---- Kasus A ----
    N = 16
    t = 0.1
    fa = lambda x: math.sin(math.pi * x) + 0.5 * math.sin(3 * math.pi * x)
    ua = selesaikanPanas(fa, N, t)
    print("KASUS A: u(x,0)=sin(pi x)+0.5 sin(3 pi x), alpha=%.2f, N=%d, t=%.2f" % (ALPHA, N, t))
    print("%4s | %7s | %11s | %11s | %10s" % ("j", "x_j", "u FFT", "u analitik", "|galat|"))
    print("-----+---------+-------------+-------------+-----------")
    for j in range(0, N + 1, 2):
        x = j * L / N
        an = analitikA(x, t)
        print("%4d | %7.4f | %11.8f | %11.8f | %10.2e" % (j, x, ua[j], an, abs(ua[j] - an)))

    # ---- Kasus B: MAE dan MSE pada beberapa waktu ----
    fb = lambda x: x * (1 - x)
    print()
    print("KASUS B: u(x,0)=x(1-x), alpha=0.10, N=16  -> MAE dan MSE pada beberapa waktu t")
    print("%6s | %12s | %12s" % ("t", "MAE", "MSE"))
    print("-------+--------------+-------------")
    for tw in (0.01, 0.05, 0.1, 0.5, 1.0):
        u = selesaikanPanas(fb, 16, tw)
        mae = mse = 0.0
        for j in range(17):
            e = u[j] - analitikB(j * L / 16, tw)
            mae += abs(e)
            mse += e * e
        print("%6.2f | %12.4e | %12.4e" % (tw, mae / 17, mse / 17))

    # ---- Pengaruh jumlah titik ----
    print()
    print("PENGARUH JUMLAH TITIK (Kasus B, t = 0.05)")
    print("%6s | %12s | %12s" % ("N", "MAE", "MSE"))
    print("-------+--------------+-------------")
    for n in (8, 16, 32, 64, 128):
        u = selesaikanPanas(fb, n, 0.05)
        mae = mse = 0.0
        for j in range(n + 1):
            e = u[j] - analitikB(j * L / n, 0.05)
            mae += abs(e)
            mse += e * e
        print("%6d | %12.4e | %12.4e" % (n, mae / (n + 1), mse / (n + 1)))

    # ======================= BAGIAN: visual =======================
    # Dua keluaran: FFT_Visual.png (profil suhu, spektrum, galat vs N) dan FFT_Heatmap.png (peta
    # warna u(x,t) yang dihitung baris demi baris untuk 100 waktu).
    Nv = 64
    xv = [j * L / Nv for j in range(Nv + 1)]
    fig, ax = plt.subplots(1, 3, figsize=(17, 5))
    fig.suptitle("FFT untuk Persamaan Difusi Panas 1-D", fontweight="bold")
    # (a) profil suhu kasus A pada beberapa waktu: garis = FFT, titik = analitik
    for tq, w in zip((0, 0.02, 0.05, 0.1, 0.2), ("black", "red", "darkorange", "green", "blue")):
        ax[0].plot(xv, selesaikanPanas(fa, Nv, tq), color=w, label="t = %g" % tq)
        tx = [j / 8 for j in range(9)]
        ax[0].plot(tx, [analitikA(v, tq) for v in tx], "o", color=w, ms=4)
    ax[0].set(title="(a) Suhu u(x,t): FFT (garis) vs analitik (titik)", xlabel="posisi x", ylabel="suhu u")
    # (b) spektrum amplitudo awal: |U_k| dari FFT data perluasan ganjil (M = 32 titik)
    Ns = 16
    Ms = 2 * Ns
    sr = [0.0] * Ms
    si = [0.0] * Ms
    for j in range(1, Ns):
        sr[j] = fa(j * L / Ns)
        sr[Ms - j] = -sr[j]
    fft(sr, si, False)
    amp = [math.hypot(sr[k], si[k]) / Ms * 2 for k in range(9)]
    ax[1].plot(range(9), amp, "o-", color="purple", label="|U_k|")
    ax[1].set(title="(b) Spektrum amplitudo hasil FFT (t = 0)", xlabel="bilangan gelombang k", ylabel="amplitudo")
    # (c) galat MAE vs N (kasus B, t = 0.05), skala log10
    lx, ly = [], []
    for n in (8, 16, 32, 64, 128):
        u = selesaikanPanas(fb, n, 0.05)
        mae = sum(abs(u[j] - analitikB(j * L / n, 0.05)) for j in range(n + 1)) / (n + 1)
        lx.append(math.log10(n))
        ly.append(math.log10(mae))
    ax[2].plot(lx, ly, "ro-", label="MAE kasus B")
    ax[2].set(title="(c) Galat MAE vs jumlah titik N", xlabel="log10(N)", ylabel="log10(MAE)")
    for a_ in ax:
        a_.grid(alpha=0.3)
        a_.legend()
    keluarkan(fig, "FFT_Visual.png")

    # Peta warna u(x,t): setiap baris = satu waktu, dihitung langsung dengan selesaikanPanas().
    kolom, baris, tMaks = 64, 100, 1.0
    peta = [selesaikanPanas(fa, kolom, tMaks * r / (baris - 1)) for r in range(baris)]
    fig2, ax2 = plt.subplots(figsize=(9, 6))
    im2 = ax2.imshow([[max(0.0, min(1.0, v / 1.3)) for v in row] for row in peta], aspect="auto",
                     extent=[0, L, tMaks, 0], cmap="jet", vmin=0, vmax=1)
    fig2.colorbar(im2, ax=ax2, label="suhu relatif (merah = panas, biru = dingin)")
    ax2.set(title="Peta suhu u(x,t): panas menyebar dan meredup", xlabel="posisi x", ylabel="waktu t")
    keluarkan(fig2, "FFT_Heatmap.png")


if __name__ == "__main__":
    main()
