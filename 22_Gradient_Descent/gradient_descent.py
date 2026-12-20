"""
Gradient Descent untuk Regresi Linear
Mata kuliah : Matematika Informatika II
Cara jalan  : python gradient_descent.py

Model y = w*x + b dengan biaya MSE: J(w,b) = (1/n) * sum (w*xi + b - yi)^2
Gradien : dJ/dw = (2/n) * sum e_i * x_i ; dJ/db = (2/n) * sum e_i , e_i = w*xi + b - yi
Pembaruan: w <- w - lr * dJ/dw ; b <- b - lr * dJ/db
"""
import math

X = [1, 2, 3, 4, 5]
Y = [2.1, 4.2, 5.9, 8.1, 9.8]


# ======================= BAGIAN: Format %g ala Java =======================
# %g Python membuang nol di belakang, sedangkan %g Java tidak. Fungsi ini
# meniru Java supaya tabel keluarannya sama persis.
def fmtG(v, prec):
    if math.isinf(v):
        return "Infinity" if v > 0 else "-Infinity"
    if math.isnan(v):
        return "NaN"
    if v == 0:
        return "%.*f" % (prec - 1, 0.0)
    s = "%.*e" % (prec - 1, v)
    eksp = int(s.split("e")[1])
    if -4 <= eksp < prec:
        return "%.*f" % (prec - 1 - eksp, v)
    return s


# ======================= BAGIAN: Fungsi biaya MSE =======================
def biaya(w, b):
    s = 0.0
    for i in range(len(X)):
        e = w * X[i] + b - Y[i]
        s += e * e
    return s / len(X)


# ======================= BAGIAN: Pelatihan gradient descent =======================
# Setiap iterasi: hitung gradien dari seluruh data, lalu geser parameter
# berlawanan arah gradien sebesar learning rate.
def latih(lr, iterasi, cetak):
    w = 0.0
    b = 0.0
    n = len(X)
    if cetak:
        print("%-5s %10s %10s %12s %12s %12s" % ("Iter", "w", "b", "dJ/dw", "dJ/db", "J"))
    for t in range(iterasi + 1):
        gw = 0.0
        gb = 0.0
        for i in range(n):
            e = w * X[i] + b - Y[i]
            gw += 2.0 / n * e * X[i]
            gb += 2.0 / n * e
        if cetak and (t <= 5 or t % 100 == 0):
            print("%-5d %10.5f %10.5f %12.5f %12.5f %12.6f" % (t, w, b, gw, gb, biaya(w, b)))
        if t == iterasi:
            break
        w -= lr * gw   # pembaruan parameter
        b -= lr * gb
    return [w, b]


# ======================= BAGIAN: Program utama =======================
def main():
    print("=== GRADIENT DESCENT - REGRESI LINEAR ===")

    # Solusi eksak (persamaan normal) sebagai pembanding
    n = len(X)
    sx = sy = sxy = sxx = 0.0
    for i in range(n):
        sx += X[i]
        sy += Y[i]
        sxy += X[i] * Y[i]
        sxx += X[i] * X[i]
    wEksak = (n * sxy - sx * sy) / (n * sxx - sx * sx)
    bEksak = (sy - wEksak * sx) / n
    print("Solusi eksak: w = %.5f, b = %.5f, J = %.6f\n" % (wEksak, bEksak, biaya(wEksak, bEksak)))

    print("Tabel iterasi, learning rate = 0.05")
    latih(0.05, 500, True)

    print("\nPerbandingan learning rate (300 iterasi)")
    print("%-10s %12s %12s %14s" % ("LR", "w", "b", "J akhir"))
    for lr in [0.001, 0.01, 0.05, 0.1]:
        p = latih(lr, 300, False)
        print("%-10.3f %12s %12s %14s" % (lr, fmtG(p[0], 4), fmtG(p[1], 4), fmtG(biaya(p[0], p[1]), 6)))
    print("\nCatatan: LR = 0.1 terlalu besar sehingga nilai J membesar (divergen).")
    p = latih(0.05, 2000, False)
    print("Prediksi x = 6 (LR 0.05, 2000 iterasi): y = %.4f" % (p[0] * 6 + p[1]))


if __name__ == "__main__":
    main()
