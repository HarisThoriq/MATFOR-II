"""
Eliminasi Gauss-Jordan
Mata kuliah : Matematika Informatika II
Cara jalan  : python eliminasi_gauss_jordan.py

Menyelesaikan sistem persamaan linear A x = b dengan Operasi Baris Elementer
(OBE) pada matriks augmented [A | b] sampai A menjadi matriks identitas.
Program juga menghitung determinan dan invers A lewat [A | I].
"""

# ======================= BAGIAN: Variabel global =======================
# Determinan dihitung sekaligus selama eliminasi: dikali pivot, dan berganti
# tanda setiap kali dua baris ditukar.
det = 1.0


# ======================= BAGIAN: Mencetak matriks =======================
# Elemen yang nilainya hampir nol dicetak 0 agar tidak muncul "-0.0000".
def cetak(judul, a):
    print(judul)
    for baris in a:
        for j in range(len(baris)):
            if j == len(baris) // 2 and len(baris) % 2 == 1:
                print("| ", end="")
            print("%9.4f" % (0.0 if abs(baris[j]) < 5e-5 else baris[j]), end="")
        print()
    print()


# ======================= BAGIAN: Eliminasi Gauss-Jordan =======================
# Untuk setiap kolom pivot p:
#   1) tukar baris bila pivot nol,
#   2) bagi baris pivot dengan pivot sehingga pivot menjadi 1,
#   3) nolkan semua elemen lain pada kolom itu (baris atas dan bawah).
def gaussJordan(a, n, tampil):
    global det
    kol = len(a[0])
    for p in range(n):
        if abs(a[p][p]) < 1e-12:
            for r in range(p + 1, n):
                if abs(a[r][p]) > 1e-12:
                    a[p], a[r] = a[r], a[p]
                    det = -det
                    if tampil:
                        print("OBE: R" + str(p + 1) + " <-> R" + str(r + 1))
                    break
        # Normalisasi baris pivot: R_p <- R_p / pivot
        pivot = a[p][p]
        det *= pivot
        for j in range(kol):
            a[p][j] /= pivot
        if tampil:
            cetak("OBE: R" + str(p + 1) + " <- R" + str(p + 1) + " / " + "%.4f" % pivot, a)
        # Nolkan seluruh elemen lain pada kolom pivot
        for i in range(n):
            if i == p:
                continue
            faktor = a[i][p]
            if abs(faktor) < 1e-12:
                continue
            for j in range(kol):
                a[i][j] -= faktor * a[p][j]
            if tampil:
                cetak("OBE: R" + str(i + 1) + " <- R" + str(i + 1) + " - (" + "%.4f" % faktor + ") R" + str(p + 1), a)


# ======================= BAGIAN: Program utama =======================
def main():
    global det
    A = [[2, 1, -1], [-3, -1, 2], [-2, 1, 2]]
    b = [8, -11, -3]
    n = 3

    # Bagian 1: SPL 3 x 3
    aug = [[float(x) for x in A[i]] + [float(b[i])] for i in range(n)]
    cetak("Matriks augmented [A | b] awal:", aug)
    gaussJordan(aug, n, True)
    print("=== Solusi SPL ===")
    for i in range(n):
        print("I%d = %.4f" % (i + 1, aug[i][n]))
    print("Determinan A = %.4f\n" % det)

    # Bagian 2: invers A lewat [A | I]
    det = 1.0
    ai = [[float(x) for x in A[i]] + [1.0 if j == i else 0.0 for j in range(n)] for i in range(n)]
    gaussJordan(ai, n, False)
    print("=== Invers A (sisi kanan [I | A^-1]) ===")
    for i in range(n):
        for j in range(n):
            print("%9.4f" % (0.0 if abs(ai[i][n + j]) < 5e-5 else ai[i][n + j]), end="")
        print()

    # Verifikasi: A * x harus sama dengan b
    print("\n=== Verifikasi A x = b ===")
    for i in range(n):
        hasil = 0.0
        for j in range(n):
            hasil += A[i][j] * aug[j][n]
        print("Persamaan %d: %.4f (b = %.1f)" % (i + 1, hasil, b[i]))


if __name__ == "__main__":
    main()
