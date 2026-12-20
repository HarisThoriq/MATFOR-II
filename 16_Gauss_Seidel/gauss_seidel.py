"""
Iterasi Gauss-Seidel (dibandingkan dengan Jacobi)
Mata kuliah : Matematika Informatika II
Cara jalan  : python gauss_seidel.py

Menyelesaikan A x = b secara iteratif:
  x_i^(k+1) = ( b_i - sum_{j<i} a_ij x_j^(k+1) - sum_{j>i} a_ij x_j^(k) ) / a_ii
Pada Gauss-Seidel nilai x terbaru langsung dipakai pada baris berikutnya,
sedangkan pada Jacobi semua x baru dihitung dari x iterasi sebelumnya.
"""

from decimal import Decimal, ROUND_HALF_UP


# Pembulatan 6 desimal "setengah ke atas" (cara pembulatan yang lazim dipakai
# di hitungan manual), karena % Python membulatkan setengah ke genap.
def f6(v):
    return str(Decimal(repr(v)).quantize(Decimal("0.000001"), rounding=ROUND_HALF_UP))


# ======================= BAGIAN: Syarat dominan diagonal =======================
# Syarat cukup konvergensi: |a_ii| > jumlah |a_ij| (j != i) untuk setiap baris.
def dominanDiagonal(A):
    n = len(A)
    for i in range(n):
        sisa = sum(abs(A[i][j]) for j in range(n) if j != i)
        print("Baris %d: |a%d%d| = %.1f  %s  jumlah lainnya = %.1f" % (
            i + 1, i + 1, i + 1, abs(A[i][i]), ">" if abs(A[i][i]) > sisa else "<=", sisa))
        if abs(A[i][i]) <= sisa:
            return False
    return True


# ======================= BAGIAN: Iterasi Gauss-Seidel =======================
# x diperbarui di tempat (in-place) sehingga baris berikutnya langsung
# memakai nilai terbaru. Berhenti bila galat maksimum < toleransi.
def gaussSeidel(A, b, x, tol, maxIter):
    n = len(b)
    print("\n--- Iterasi Gauss-Seidel ---")
    print("%4s %12s %12s %12s %14s" % ("k", "x1", "x2", "x3", "galat maks"))
    for k in range(1, maxIter + 1):
        galat = 0.0
        for i in range(n):
            jumlah = b[i]
            for j in range(n):
                if j != i:
                    jumlah -= A[i][j] * x[j]
            baru = jumlah / A[i][i]
            galat = max(galat, abs(baru - x[i]))
            x[i] = baru                       # langsung diperbarui
        print("%4d %12s %12s %12s %14.2e" % (k, f6(x[0]), f6(x[1]), f6(x[2]), galat))
        if galat < tol:
            return k
    return maxIter


# ======================= BAGIAN: Iterasi Jacobi (pembanding) =======================
# Seluruh x baru dihitung dari x lama, baru disalin setelah satu putaran penuh.
def jacobi(A, b, x, tol, maxIter):
    n = len(b)
    for k in range(1, maxIter + 1):
        baru = [0.0] * n
        galat = 0.0
        for i in range(n):
            jumlah = b[i]
            for j in range(n):
                if j != i:
                    jumlah -= A[i][j] * x[j]
            baru[i] = jumlah / A[i][i]
            galat = max(galat, abs(baru[i] - x[i]))
        for i in range(n):
            x[i] = baru[i]
        if galat < tol:
            return k
    return maxIter


# ======================= BAGIAN: Program utama =======================
def main():
    A = [[4, -1, 1], [4, -8, 1], [-2, 1, 5]]
    b = [7, -21, 15]
    tol = 1e-6

    print("SPL: 4x1 - x2 + x3 = 7 ; 4x1 - 8x2 + x3 = -21 ; -2x1 + x2 + 5x3 = 15")
    print("Cek dominan diagonal:")
    print("Hasil: " + ("dominan diagonal (konvergen dijamin)" if dominanDiagonal(A) else "TIDAK dominan"))

    xGS = [0.0, 0.0, 0.0]               # tebakan awal (0,0,0)
    iterGS = gaussSeidel(A, b, xGS, tol, 100)

    xJ = [0.0, 0.0, 0.0]
    iterJ = jacobi(A, b, xJ, tol, 100)

    print("\n--- Perbandingan ---")
    print("%-14s %8s %12s %12s %12s" % ("Metode", "Iterasi", "x1", "x2", "x3"))
    print("%-14s %8d %12s %12s %12s" % ("Gauss-Seidel", iterGS, f6(xGS[0]), f6(xGS[1]), f6(xGS[2])))
    print("%-14s %8d %12s %12s %12s" % ("Jacobi", iterJ, f6(xJ[0]), f6(xJ[1]), f6(xJ[2])))
    print("Solusi eksak   : x1 = 2, x2 = 4, x3 = 3")


if __name__ == "__main__":
    main()
