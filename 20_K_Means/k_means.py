"""
K-Means Clustering: mengelompokkan 12 mahasiswa (jam belajar, nilai kuis) menjadi k = 3 klaster.
Rujukan: lihat Jurnal_Rujukan.txt di folder ini.

============================ PENJELASAN SINGKAT PROGRAM ============================
TUJUAN   : mengelompokkan data tanpa label (pembelajaran tak terawasi).
IDE      : ulangi dua langkah sampai tidak ada perubahan:
           (1) Penetapan  : tiap titik masuk klaster dengan centroid TERDEKAT (jarak Euclidean).
           (2) Pembaruan  : centroid baru = rata-rata semua anggota klaster.
           Tujuan akhirnya meminimumkan SSE = jumlah kuadrat jarak titik ke centroidnya.
CATATAN  : centroid awal dipilih tetap (data ke-1, ke-6, ke-12) supaya hasil selalu sama
           dan bisa diikuti dengan hitungan manual.
VISUAL   : KMeans_Visual.png : (a) titik berwarna per klaster, centroid akhir dan lintasan
           perpindahan centroid, (b) SSE tiap iterasi (turun lalu datar).
CARA JALAN: python k_means.py   (butuh numpy dan matplotlib)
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

# ======================= BAGIAN: jarak(), jarak Euclidean =======================
# Jarak dua titik d = akar((x1 - x2)^2 + (y1 - y2)^2). Dipakai pada penetapan klaster dan SSE.
def jarak(a, b):
    return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)


# ======================= BAGIAN: main(), iterasi K-Means =======================
# Data 12 mahasiswa (jam belajar, nilai kuis), k = 3, centroid awal = data ke-1, ke-6, ke-12 supaya
# hasil tetap. Tiap iterasi mencetak anggota klaster, centroid baru, dan apakah ada perubahan.
# Program berhenti saat keanggotaan tidak berubah dan mencetak SSE akhir.
def main():
    data = [(1, 50), (1.5, 55), (2, 52), (2.5, 60), (3, 65), (3.5, 68),
            (4, 72), (4.5, 75), (5, 80), (6, 88), (6.5, 92), (7, 95)]
    k, n = 3, len(data)
    awal = [0, 5, 11]                                   # indeks data untuk centroid awal
    pusat = [list(data[a]) for a in awal]
    label = [-1] * n
    riwayat = [[list(p) for p in pusat]]                # posisi centroid tiap iterasi (untuk gambar)
    riwayatSse = []

    for iter_ in range(1, 101):
        # Langkah 1: tetapkan tiap titik ke centroid terdekat
        berubah = False
        sseIter = 0.0
        print("\n=== Iterasi %d ===" % iter_)
        print("%-4s %6s %6s %8s %8s %8s %8s" % ("No", "Jam", "Nilai", "d(C1)", "d(C2)", "d(C3)", "Klaster"))
        for i in range(n):
            terbaik = 0
            d = [jarak(data[i], pusat[c]) for c in range(k)]
            for c in range(k):
                if d[c] < d[terbaik]:
                    terbaik = c
            if label[i] != terbaik:
                label[i] = terbaik
                berubah = True
            sseIter += d[terbaik] ** 2
            print("%-4d %6.1f %6.1f %8.3f %8.3f %8.3f %8s" % (i + 1, data[i][0], data[i][1], d[0], d[1], d[2], "C" + str(terbaik + 1)))
        riwayatSse.append(sseIter)
        # Langkah 2: hitung ulang centroid = rata-rata anggota klaster
        for c in range(k):
            anggota = [data[i] for i in range(n) if label[i] == c]
            if anggota:
                pusat[c][0] = sum(p[0] for p in anggota) / len(anggota)
                pusat[c][1] = sum(p[1] for p in anggota) / len(anggota)
            print("Centroid C%d = (%.4f, %.4f)  anggota = %d" % (c + 1, pusat[c][0], pusat[c][1], len(anggota)))
        riwayat.append([list(p) for p in pusat])
        if not berubah:
            print("Tidak ada perubahan klaster -> konvergen.")
            break

    # Hasil akhir dan SSE (jumlah kuadrat galat dalam klaster)
    sse = 0.0
    print("\n=== Hasil Akhir ===")
    for c in range(k):
        anggota = [i for i in range(n) if label[i] == c]
        for i in anggota:
            sse += jarak(data[i], pusat[c]) ** 2
        print("Klaster C%d: pusat (%.4f, %.4f) anggota: %s" % (c + 1, pusat[c][0], pusat[c][1], " ".join(str(i + 1) for i in anggota)))
    print("SSE = %.4f" % sse)

    # ======================= BAGIAN: visual =======================
    # (a) titik diwarnai per klaster, centroid hitam berlabel C1..C3, garis putus = jalur perpindahan
    # centroid dari posisi awal ke akhir. (b) SSE tiap iterasi: turun lalu datar saat konvergen.
    warna = ["tab:blue", "tab:orange", "tab:green"]
    fig, ax = plt.subplots(1, 2, figsize=(14, 5.5))
    fig.suptitle("K-Means Clustering", fontweight="bold")
    for c in range(k):
        px = [r[c][0] for r in riwayat]
        py = [r[c][1] for r in riwayat]
        ax[0].plot(px, py, "--", color=warna[c], lw=1)
        ang = [data[i] for i in range(n) if label[i] == c]
        ax[0].scatter([p[0] for p in ang], [p[1] for p in ang], color=warna[c], s=60, label="klaster C%d" % (c + 1))
        ax[0].scatter(pusat[c][0], pusat[c][1], color="black", marker="X", s=140, zorder=5)
        ax[0].annotate("C%d" % (c + 1), (pusat[c][0], pusat[c][1]), textcoords="offset points", xytext=(6, 6), fontweight="bold")
    ax[0].set(title="(a) Hasil klaster (k = 3)", xlabel="jam belajar per hari", ylabel="nilai kuis", xlim=(0.5, 7.5), ylim=(45, 112))
    ax[1].plot(range(1, len(riwayatSse) + 1), riwayatSse, "ro-", label="SSE")
    ax[1].set(title="(b) SSE tiap iterasi", xlabel="iterasi", ylabel="SSE")
    for a_ in ax:
        a_.grid(alpha=0.3)
        a_.legend()
    keluarkan(fig, "KMeans_Visual.png")


if __name__ == "__main__":
    main()
