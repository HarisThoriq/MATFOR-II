"""
Algoritma Dijkstra: jalur terpendek pada graf berbobot (rute kampus, jarak dalam meter).
Rujukan: lihat Jurnal_Rujukan.txt di folder ini.

============================ PENJELASAN SINGKAT PROGRAM ============================
TUJUAN   : mencari jalur terpendek dari satu simpul asal (Gerbang) ke semua simpul lain pada
           graf berbobot tak negatif.
IDE      : "serakah" (greedy). Tiap langkah pilih simpul yang jaraknya paling kecil dan belum
           final, tandai final, lalu RELAKSASI semua tetangganya:
           jika jarak[u] + bobot(u,v) < jarak[v] maka jarak[v] diperbarui dan induk[v] = u.
STRUKTUR : matriks ketetanggaan g[u][v] (0 = tidak ada sisi), larik jarak, induk, selesai.
KOMPLEKSITAS: O(V^2) untuk versi larik ini.
VISUAL   : Dijkstra_Visual.png : gambar graf, bobot di tiap sisi, jarak terpendek di tiap simpul,
           dan jalur terpendek Gerbang ke Asrama diwarnai merah tebal.
CARA JALAN: python dijkstra.py   (butuh numpy dan matplotlib)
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
INF = float("inf")
simpul = ["Gerbang", "Rektorat", "Perpustakaan", "FST", "FEB", "Masjid", "Kantin", "Asrama"]


# ======================= BAGIAN: buatGraf(), data graf =======================
# Simpul adalah delapan lokasi kampus. Graf disimpan sebagai matriks ketetanggaan g[u][v]
# (0 berarti tidak ada jalan). Sisi tak berarah sehingga g[u][v] = g[v][u].
def buatGraf():
    n = len(simpul)
    g = [[0] * n for _ in range(n)]
    sisi = [(0, 1, 300), (0, 5, 450), (1, 2, 200), (1, 3, 500), (2, 3, 250), (2, 4, 400),
            (3, 6, 150), (4, 6, 300), (5, 6, 350), (5, 7, 600), (6, 7, 200)]
    for u, v, w in sisi:
        g[u][v] = w
        g[v][u] = w
    return g


def main():
    g = buatGraf()
    n = len(simpul)
    asal, tujuan = 0, 7
    jarak = [INF] * n
    induk = [-1] * n
    selesai = [False] * n
    jarak[asal] = 0

    print("Asal: " + simpul[asal] + " | Tujuan: " + simpul[tujuan])

    # ======================= BAGIAN: proses utama Dijkstra =======================
    # Tiap putaran: pilih u belum final dengan jarak[u] terkecil, tandai final, lalu untuk setiap
    # tetangga v belum final lakukan relaksasi: jika jarak[u] + g[u][v] < jarak[v] maka jarak[v]
    # diperbarui dan induk[v] = u. Tabel jarak setiap langkah dicetak. Kompleksitas O(V^2).
    for langkah in range(1, n + 1):
        u = -1
        for i in range(n):
            if not selesai[i] and (u == -1 or jarak[i] < jarak[u]):
                u = i
        if jarak[u] == INF:
            break
        selesai[u] = True
        for v in range(n):
            if g[u][v] > 0 and not selesai[v] and jarak[u] + g[u][v] < jarak[v]:
                jarak[v] = jarak[u] + g[u][v]    # relaksasi sisi (u,v): ketemu jalan lebih pendek lewat u
                induk[v] = u
        print("\nLangkah %d: simpul dipilih = %s (jarak %d)" % (langkah, simpul[u], jarak[u]))
        print("%-14s %8s %-14s" % ("Simpul", "Jarak", "Induk"))
        for i in range(n):
            print("%-14s %8s %-14s" % (simpul[i], "INF" if jarak[i] == INF else str(jarak[i]),
                                      "-" if induk[i] == -1 else simpul[induk[i]]))

    # ======================= BAGIAN: rekonstruksi jalur =======================
    # Dari tujuan, ikuti induk mundur sampai asal lalu dibalik.
    # Hasil: Gerbang -> Masjid -> Kantin -> Asrama = 1000 m.
    jalur = []
    v = tujuan
    while v != -1:
        jalur.append(simpul[v])
        v = induk[v]
    jalur.reverse()
    print("\nJalur terpendek: " + " -> ".join(jalur))
    print("Total jarak    : " + str(jarak[tujuan]) + " meter")

    print("\nJarak terpendek dari " + simpul[asal] + " ke semua simpul:")
    for i in range(n):
        print("  %-14s %5d m" % (simpul[i], jarak[i]))

    # ======================= BAGIAN: visual =======================
    # Posisi simpul di gambar hanya untuk tampilan (bukan skala sebenarnya). Sisi di jalur terpendek
    # digambar merah tebal; angka di dalam lingkaran = jarak terpendek dari Gerbang.
    pos = [(0.7, 3.1), (2.9, 4.5), (5.2, 5.1), (5.6, 3.4), (7.6, 5.1), (3.3, 1.0), (6.2, 1.8), (9.0, 1.0)]
    pakai = set()
    for i in range(len(jalur) - 1):
        p, q = simpul.index(jalur[i]), simpul.index(jalur[i + 1])
        pakai.add((min(p, q), max(p, q)))
    fig, ax = plt.subplots(figsize=(11, 6.4))
    for u in range(n):
        for v in range(u + 1, n):
            if g[u][v] == 0:
                continue
            merah = (u, v) in pakai
            ax.plot([pos[u][0], pos[v][0]], [pos[u][1], pos[v][1]],
                    color="red" if merah else "#aaaaaa", lw=5 if merah else 1.8, zorder=1)
            ax.text((pos[u][0] + pos[v][0]) / 2, (pos[u][1] + pos[v][1]) / 2, str(g[u][v]), ha="center", va="center",
                    fontweight="bold", color="red" if merah else "black",
                    bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none"), zorder=3)
    for i in range(n):
        ax.scatter(*pos[i], s=1600, color="red" if simpul[i] in jalur else "tab:blue", zorder=2)
        ax.text(pos[i][0], pos[i][1], str(jarak[i]), ha="center", va="center", color="white", fontweight="bold", zorder=4)
        ax.text(pos[i][0], pos[i][1] - 0.55, simpul[i], ha="center", va="top")
    ax.set_title("Dijkstra: jalur terpendek Gerbang -> Asrama = %d m" % jarak[tujuan], fontweight="bold")
    ax.set_xlim(-0.3, 10)
    ax.set_ylim(-0.2, 5.8)
    ax.axis("off")
    fig.text(0.5, 0.02, "Angka di dalam lingkaran = jarak terpendek dari Gerbang (m). Angka di garis = bobot sisi (m).", ha="center")
    keluarkan(fig, "Dijkstra_Visual.png")


if __name__ == "__main__":
    main()
