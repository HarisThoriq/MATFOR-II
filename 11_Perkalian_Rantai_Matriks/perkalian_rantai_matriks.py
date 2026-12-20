"""
Perkalian Rantai Matriks (Matrix Chain Multiplication / MCM)
Mata kuliah : Matematika Informatika II
Cara jalan  : python perkalian_rantai_matriks.py

Masalah: mengalikan A1 x A2 x ... x An. Hasilnya sama untuk semua urutan
pengurungan, tetapi jumlah perkalian skalarnya berbeda jauh. Pemrograman
dinamis dipakai untuk mencari urutan dengan biaya paling kecil.
Rumus: m[i][j] = min_{i<=k<j} ( m[i][k] + m[k+1][j] + p[i-1]*p[k]*p[j] )
"""

# ======================= BAGIAN: Variabel global =======================
# m[i][j] = biaya minimum mengalikan Ai..Aj
# s[i][j] = titik pemisah k yang memberi biaya minimum
# hitungKali = pencacah perkalian skalar pada perkalian matriks nyata
m = []
s = []
hitungKali = 0


# ======================= BAGIAN: Pemrograman dinamis (tabel m dan s) =======================
# p adalah array dimensi: matriks Ai berukuran p[i-1] x p[i].
# Tabel diisi dari rantai terpendek (panjang 2) sampai rantai penuh (panjang n).
# Untuk tiap sel (i, j) dicoba semua titik pemisah k dan dipilih yang termurah.
def rantai(p):
    global m, s
    n = len(p) - 1                      # jumlah matriks
    m = [[0] * (n + 1) for _ in range(n + 1)]
    s = [[0] * (n + 1) for _ in range(n + 1)]
    for panjang in range(2, n + 1):
        for i in range(1, n - panjang + 2):
            j = i + panjang - 1
            m[i][j] = float("inf")
            for k in range(i, j):
                q = m[i][k] + m[k + 1][j] + p[i - 1] * p[k] * p[j]
                if q < m[i][j]:
                    m[i][j] = q
                    s[i][j] = k
            m[i][j] = int(m[i][j])


# ======================= BAGIAN: Membentuk string pengurungan optimal =======================
# Rekursif memakai tabel s: (Ai..Ak) x (Ak+1..Aj).
def kurung(i, j):
    if i == j:
        return "A" + str(i)
    k = s[i][j]
    return "(" + kurung(i, k) + " x " + kurung(k + 1, j) + ")"


# ======================= BAGIAN: Perkalian matriks nyata =======================
# Perkalian biasa tiga lapis; setiap perkalian skalar dihitung supaya biaya
# teoretis dari tabel dapat dibuktikan dengan angka nyata.
def kali(a, b):
    global hitungKali
    r, c, t = len(a), len(b[0]), len(b)
    hasil = [[0] * c for _ in range(r)]
    for i in range(r):
        for j in range(c):
            for k in range(t):
                hasil[i][j] += a[i][k] * b[k][j]
                hitungKali += 1
    return hasil


# Mengisi matriks dengan pola deterministik supaya hasil selalu sama
def isi(baris, kolom, geser):
    return [[(i + 2 * j + geser) % 5 + 1 for j in range(kolom)] for i in range(baris)]


# ======================= BAGIAN: Menampilkan tabel =======================
def tampilTabel(nama, t, n):
    print("Tabel " + nama + ":")
    print("%6s" % "", end="")
    for j in range(1, n + 1):
        print("%9d" % j, end="")
    print()
    for i in range(1, n + 1):
        print("%6d" % i, end="")
        for j in range(1, n + 1):
            print("%9s" % "-" if j < i else "%9d" % t[i][j], end="")
        print()


# ======================= BAGIAN: Menyelesaikan satu kasus =======================
def selesaikan(judul, p):
    n = len(p) - 1
    print("=== " + judul + " ===")
    for i in range(n):
        print("A%d berukuran %d x %d" % (i + 1, p[i], p[i + 1]))
    rantai(p)
    tampilTabel("m (biaya minimum)", m, n)
    tampilTabel("s (titik pemisah k)", s, n)
    print("Pengurungan optimal : " + kurung(1, n))
    print("Biaya minimum       : " + str(m[1][n]) + " perkalian skalar")
    print()


# ======================= BAGIAN: Program utama =======================
def main():
    global hitungKali
    # Kasus 1 (juga dihitung manual): A1 10x30, A2 30x5, A3 5x60
    selesaikan("Kasus 1: tiga matriks", [10, 30, 5, 60])

    # Kasus 2: empat matriks
    selesaikan("Kasus 2: empat matriks", [40, 20, 30, 10, 30])

    # Pembuktian dengan perkalian matriks nyata untuk Kasus 1
    print("=== Pembuktian dengan perkalian matriks nyata (Kasus 1) ===")
    A1, A2, A3 = isi(10, 30, 0), isi(30, 5, 1), isi(5, 60, 2)

    hitungKali = 0
    hasil1 = kali(kali(A1, A2), A3)
    biaya1 = hitungKali

    hitungKali = 0
    hasil2 = kali(A1, kali(A2, A3))
    biaya2 = hitungKali

    print("(A1 x A2) x A3 : " + str(biaya1) + " perkalian skalar")
    print("A1 x (A2 x A3) : " + str(biaya2) + " perkalian skalar")
    sama = all(hasil1[i][j] == hasil2[i][j] for i in range(10) for j in range(60))
    print("Hasil kedua urutan sama persis : " + ("true" if sama else "false"))
    print("Penghematan: %.1f%% dibanding urutan terburuk" % (100.0 * (biaya2 - biaya1) / biaya2))


if __name__ == "__main__":
    main()
