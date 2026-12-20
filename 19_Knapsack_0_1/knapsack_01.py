"""
Knapsack 0/1 dengan Pemrograman Dinamis.
Rujukan: lihat Jurnal_Rujukan.txt di folder ini.

============================ PENJELASAN SINGKAT PROGRAM ============================
TUJUAN   : memilih barang agar total nilai maksimum tanpa melebihi kapasitas tas
           (tiap barang boleh diambil sekali saja, jadi disebut 0/1).
IDE      : pemrograman dinamis. K[i][w] = nilai terbesar memakai i barang pertama dengan
           kapasitas w.  Untuk barang i ada dua pilihan:
             tidak diambil -> K[i-1][w]
             diambil (jika muat) -> K[i-1][w - berat_i] + nilai_i
           lalu ambil yang lebih besar.
ALUR     : (1) isi tabel K baris demi baris. (2) cetak tabel. (3) penelusuran balik: jika
           K[i][w] != K[i-1][w] berarti barang i diambil. (4) bagian VISUAL.
VISUAL   : Knapsack_Visual.png : tabel DP berwarna (makin besar nilai makin gelap), sel yang
           dilalui penelusuran balik diberi bingkai merah, barang terpilih ditulis di bawah.
CARA JALAN: python knapsack_01.py   (butuh numpy dan matplotlib)
====================================================================================
"""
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
    nama = ["Laptop", "Buku", "Kamera", "Charger", "Jaket"]
    berat = [3, 2, 4, 1, 2]
    nilai = [10, 6, 8, 3, 5]
    kapasitas = 7
    n = len(nama)

    # ======================= BAGIAN: pengisian tabel DP =======================
    # K[i][w] = nilai terbesar yang bisa diperoleh dengan i barang pertama pada kapasitas w.
    # Pilihan 1: barang i tidak diambil -> K[i-1][w].
    # Pilihan 2 (jika muat): ambil barang i -> K[i-1][w - berat] + nilai. Dipilih yang terbesar.
    # Baris 0 dan kolom 0 bernilai 0 (tanpa barang atau tanpa kapasitas).
    K = [[0] * (kapasitas + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for w in range(kapasitas + 1):
            K[i][w] = K[i - 1][w]                           # pilihan 1: item i tidak diambil
            if berat[i - 1] <= w:                           # item i diambil jika muat
                K[i][w] = max(K[i][w], K[i - 1][w - berat[i - 1]] + nilai[i - 1])

    print("Data item (kapasitas tas = %d kg):" % kapasitas)
    print("%-4s %-9s %6s %6s" % ("No", "Item", "Berat", "Nilai"))
    for i in range(n):
        print("%-4d %-9s %6d %6d" % (i + 1, nama[i], berat[i], nilai[i]))

    print("\nTabel DP K[i][w]:")
    print("%-10s" % "i \\ w" + "".join("%4d" % w for w in range(kapasitas + 1)))
    for i in range(n + 1):
        etiket = "0 (kosong)" if i == 0 else "%d %s" % (i, nama[i - 1][:6])
        print("%-10s" % etiket + "".join("%4d" % K[i][w] for w in range(kapasitas + 1)))

    # ======================= BAGIAN: penelusuran balik (backtracking) =======================
    # Mulai dari K[n][W]. Jika K[i][w] berbeda dari K[i-1][w], barang i pasti diambil, lalu
    # kapasitas dikurangi berat barang itu. Jika sama, barang i tidak dipakai.
    print("\nPenelusuran balik:")
    w = kapasitas
    totalBerat = 0
    diambil = [False] * n
    jejak = []                                   # sel (i, w) yang dilalui, untuk gambar
    for i in range(n, 0, -1):
        jejak.append((i, w))
        if K[i][w] != K[i - 1][w]:
            diambil[i - 1] = True
            print("Item %d (%s): K[%d][%d]=%d != K[%d][%d]=%d -> DIAMBIL, w menjadi %d"
                  % (i, nama[i - 1], i, w, K[i][w], i - 1, w, K[i - 1][w], w - berat[i - 1]))
            w -= berat[i - 1]
            totalBerat += berat[i - 1]
        else:
            print("Item %d (%s): K[%d][%d]=%d == K[%d][%d]=%d -> tidak diambil"
                  % (i, nama[i - 1], i, w, K[i][w], i - 1, w, K[i - 1][w]))
    jejak.append((0, w))
    print("\nItem terpilih:" + "".join(" " + nama[i] for i in range(n) if diambil[i]))
    print("Total berat : %d kg" % totalBerat)
    print("Nilai maksimum : %d" % K[n][kapasitas])

    # ======================= BAGIAN: visual =======================
    # Tabel DP digambar sebagai peta warna: makin gelap makin besar nilainya. Bingkai merah
    # menandai sel yang dilalui penelusuran balik.
    maks = K[n][kapasitas]
    fig, ax = plt.subplots(figsize=(9.5, 6))
    ax.imshow(K, cmap="Blues", vmin=0, vmax=maks * 1.15, aspect="auto")
    for i in range(n + 1):
        for w2 in range(kapasitas + 1):
            ax.text(w2, i, str(K[i][w2]), ha="center", va="center", fontweight="bold",
                    color="white" if K[i][w2] > 0.6 * maks else "black")
    for (i, w2) in jejak:
        ax.add_patch(plt.Rectangle((w2 - 0.45, i - 0.45), 0.9, 0.9, fill=False, ec="red", lw=3))
    ax.set_xticks(range(kapasitas + 1))
    ax.set_xticklabels(["w=%d" % w2 for w2 in range(kapasitas + 1)])
    ax.set_yticks(range(n + 1))
    ax.set_yticklabels(["i=0 (kosong)"] + ["i=%d %s (%dkg,%d)" % (i + 1, nama[i], berat[i], nilai[i]) for i in range(n)])
    ax.xaxis.tick_top()
    ax.set_title("Knapsack 0/1: tabel DP, nilai maksimum = %d\n" % maks + "(bingkai merah = jalur penelusuran balik)", fontweight="bold", pad=34)
    terpilih = ", ".join(nama[i] for i in range(n) if diambil[i])
    fig.text(0.5, 0.02, "Barang terpilih: %s  | total berat %d kg" % (terpilih, totalBerat), ha="center", fontweight="bold")
    keluarkan(fig, "Knapsack_Visual.png")


if __name__ == "__main__":
    main()
