"""
Naive Bayes dengan Laplace Smoothing
Mata kuliah : Matematika Informatika II
Cara jalan  : python naive_bayes.py

Teorema Bayes dengan asumsi atribut saling bebas:
  P(Ck | x) ~ P(Ck) * Product_i P(xi | Ck)
  P(xi | Ck) = (count + alpha) / (nKelas + alpha * jumlahNilaiAtribut)   (Laplace)
"""

# ======================= BAGIAN: Data dan parameter =======================
ATRIBUT = ["IPK", "Kehadiran", "Tugas"]
NILAI = [
    ["Tinggi", "Sedang", "Rendah"],
    ["Tinggi", "Rendah"],
    ["Rajin", "Malas"],
]
KELAS = ["Ya", "Tidak"]

# Data latih: IPK, Kehadiran, Tugas, Lulus tepat waktu
DATA = [
    ["Tinggi", "Tinggi", "Rajin", "Ya"],
    ["Tinggi", "Tinggi", "Malas", "Ya"],
    ["Tinggi", "Rendah", "Rajin", "Ya"],
    ["Sedang", "Tinggi", "Rajin", "Ya"],
    ["Sedang", "Tinggi", "Malas", "Ya"],
    ["Sedang", "Rendah", "Rajin", "Ya"],
    ["Sedang", "Rendah", "Malas", "Tidak"],
    ["Rendah", "Tinggi", "Rajin", "Ya"],
    ["Rendah", "Tinggi", "Malas", "Tidak"],
    ["Rendah", "Rendah", "Rajin", "Tidak"],
    ["Rendah", "Rendah", "Malas", "Tidak"],
    ["Sedang", "Rendah", "Malas", "Tidak"],
]

ALPHA = 1.0  # parameter Laplace smoothing


# ======================= BAGIAN: Prior =======================
# P(Ck) = jumlah data kelas k / jumlah seluruh data
def prior(kelas):
    n = sum(1 for r in DATA if r[3] == kelas)
    return n / len(DATA)


# ======================= BAGIAN: Likelihood dengan Laplace smoothing =======================
# Smoothing mencegah peluang 0 bila suatu nilai atribut tidak pernah muncul
# pada suatu kelas di data latih.
def likelihood(attr, nilai, kelas):
    nKelas = 0
    cocok = 0
    for r in DATA:
        if r[3] == kelas:
            nKelas += 1
            if r[attr] == nilai:
                cocok += 1
    return (cocok + ALPHA) / (nKelas + ALPHA * len(NILAI[attr]))


# ======================= BAGIAN: Program utama =======================
def main():
    print("=== NAIVE BAYES + LAPLACE SMOOTHING (alpha = " + str(ALPHA) + ") ===")
    print("Jumlah data latih: " + str(len(DATA)))
    for k in KELAS:
        print("P(Lulus=%-5s) = %.4f" % (k, prior(k)))

    print("\nTabel Likelihood P(atribut=nilai | Lulus)")
    print("%-10s %-8s %10s %10s" % ("Atribut", "Nilai", "Ya", "Tidak"))
    for a in range(len(ATRIBUT)):
        for v in NILAI[a]:
            print("%-10s %-8s %10.4f %10.4f" % (ATRIBUT[a], v, likelihood(a, v, "Ya"), likelihood(a, v, "Tidak")))

    # Beberapa data uji
    uji = [
        ["Sedang", "Tinggi", "Malas"],
        ["Rendah", "Rendah", "Rajin"],
        ["Tinggi", "Rendah", "Malas"],
    ]
    for x in uji:
        print("\nData uji: IPK=" + x[0] + ", Kehadiran=" + x[1] + ", Tugas=" + x[2])
        skor = [0.0] * len(KELAS)
        total = 0.0
        for k in range(len(KELAS)):
            p = prior(KELAS[k])
            sb = "  P(%s) x %.4f" % (KELAS[k], prior(KELAS[k]))
            for a in range(len(ATRIBUT)):
                l = likelihood(a, x[a], KELAS[k])
                p *= l
                sb += " x %.4f" % l
            skor[k] = p
            total += p
            print("%s = %.6f" % (sb, p))
        best = 0 if skor[0] >= skor[1] else 1
        for k in range(len(KELAS)):
            print("  Posterior(%s) = %.4f (%.2f%%)" % (KELAS[k], skor[k] / total, 100 * skor[k] / total))
        print("  => Prediksi lulus tepat waktu: " + KELAS[best])


if __name__ == "__main__":
    main()
