"""
Regresi Linear Berganda: Y = b0 + b1*X1 + b2*X2 (durasi berlari dari umur dan berat badan).
Rujukan: lihat Jurnal_Rujukan.txt di folder ini. DATA DI SINI ADALAH DATA ILUSTRASI buatan sendiri,
bukan data jurnal.

Koefisien dicari dari persamaan normal (X^T X) b = X^T Y, diselesaikan dengan eliminasi Gauss
(pivoting parsial) buatan sendiri.

Cara menjalankan:  python regresi_linear_berganda.py
"""


# ======================= BAGIAN: gauss(), eliminasi Gauss dengan pivoting parsial =======================
# Menyelesaikan A x = b. Tahap maju: untuk tiap kolom k pilih baris dengan elemen terbesar sebagai pivot
# (menjaga ketelitian), lalu nolkan elemen di bawahnya. Tahap mundur (substitusi): hitung x dari
# baris terakhir ke atas.
def gauss(A, b):
    n = len(b)
    M = [list(A[i]) + [b[i]] for i in range(n)]
    for k in range(n):
        p = k
        for i in range(k + 1, n):
            if abs(M[i][k]) > abs(M[p][k]):
                p = i
        M[k], M[p] = M[p], M[k]
        for i in range(k + 1, n):
            f = M[i][k] / M[k][k]
            for j in range(k, n + 1):
                M[i][j] -= f * M[k][j]
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        s = M[i][n]
        for j in range(i + 1, n):
            s -= M[i][j] * x[j]
        x[i] = s / M[i][i]
    return x


def main():
    # ======================= BAGIAN: data dan persamaan normal =======================
    # Data: umur (X1), berat badan (X2), durasi berlari (Y). Matriks desain X berkolom [1, X1, X2];
    # lalu dibentuk XtX (3x3) dan XtY (3 elemen).
    umur = [20, 22, 25, 28, 30, 34, 38, 41, 45, 50]
    berat = [55, 62, 58, 70, 65, 80, 72, 85, 78, 90]
    durasi = [62, 58, 60, 49, 54, 38, 45, 33, 39, 27]
    n = len(umur)

    X = [[1, umur[i], berat[i]] for i in range(n)]
    XtX = [[sum(X[i][a] * X[i][b] for i in range(n)) for b in range(3)] for a in range(3)]
    XtY = [sum(X[i][a] * durasi[i] for i in range(n)) for a in range(3)]

    print("=== Matriks XtX ===")
    for r in XtX:
        print("%10.1f %10.1f %10.1f" % (r[0], r[1], r[2]))
    print("XtY = [%.1f, %.1f, %.1f]" % (XtY[0], XtY[1], XtY[2]))

    beta = gauss(XtX, XtY)
    print("\nPersamaan: Y = %.4f + (%.4f)*Umur + (%.4f)*Berat" % (beta[0], beta[1], beta[2]))

    # ======================= BAGIAN: prediksi, residual, R^2 =======================
    # R^2 = 1 - SSE/SST. R^2 adjusted menghukum penambahan variabel: 1 - (SSE/(n-3)) / (SST/(n-1)).
    meanY = sum(durasi) / n
    sst = sse = 0.0
    print("\n No | Umur | Berat | Y asli | Y prediksi | Residual")
    for i in range(n):
        yhat = beta[0] + beta[1] * umur[i] + beta[2] * berat[i]
        e = durasi[i] - yhat
        sse += e * e
        sst += (durasi[i] - meanY) ** 2
        print("%3d | %4.0f | %5.0f | %6.1f | %10.3f | %8.3f" % (i + 1, umur[i], berat[i], durasi[i], yhat, e))
    r2 = 1 - sse / sst
    r2adj = 1 - (sse / (n - 3)) / (sst / (n - 1))
    print("\nSSE = %.4f  SST = %.4f" % (sse, sst))
    print("R^2 = %.4f  R^2 adjusted = %.4f" % (r2, r2adj))

    u, w = 35, 68
    print("Prediksi durasi untuk umur %.0f th, berat %.0f kg = %.2f menit" % (u, w, beta[0] + beta[1] * u + beta[2] * w))


if __name__ == "__main__":
    main()
