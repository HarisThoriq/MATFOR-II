"""
Hill Cipher
Mata kuliah : Matematika Informatika II
Cara jalan  : python hill_cipher.py

Enkripsi blok huruf dengan matriks kunci K (n x n) modulo 26:
  C = K * P (mod 26) ; P = K^-1 * C (mod 26)
  K^-1 = (det K)^-1 * adj(K) (mod 26), kunci valid bila FPB(det K, 26) = 1.
"""


def mod(a, m):
    return ((a % m) + m) % m


# ======================= BAGIAN: Determinan dan minor =======================
# Determinan lewat ekspansi kofaktor (cukup untuk n kecil).
def det(a):
    n = len(a)
    if n == 1:
        return a[0][0]
    if n == 2:
        return a[0][0] * a[1][1] - a[0][1] * a[1][0]
    d = 0
    for j in range(n):
        d += (1 if j % 2 == 0 else -1) * a[0][j] * det(minor(a, 0, j))
    return d


def minor(a, r, c):
    return [[a[i][j] for j in range(len(a)) if j != c] for i in range(len(a)) if i != r]


# ======================= BAGIAN: Invers modulo =======================
# Invers perkalian modulo m dengan mencoba semua x (m = 26).
def invMod(a, m):
    a = mod(a, m)
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return -1  # tidak punya invers


# Invers matriks modulo 26 = invDet * adj(K) mod 26
def inversMatriks(k):
    n = len(k)
    d = mod(det(k), 26)
    di = invMod(d, 26)
    if di == -1:
        raise ValueError("Kunci tidak valid, det = " + str(d) + " tidak koprima dengan 26")
    inv = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            kofaktor = (1 if (i + j) % 2 == 0 else -1) * (1 if n == 1 else det(minor(k, i, j)))
            inv[j][i] = mod(di * kofaktor, 26)  # transpos kofaktor = adjugat
    return inv


# ======================= BAGIAN: Enkripsi / dekripsi blok =======================
# Teks dipecah menjadi blok n huruf, tiap blok dikali matriks kunci mod 26.
def proses(teks, k):
    n = len(k)
    hasil = ""
    for p in range(0, len(teks), n):
        for i in range(n):
            s = 0
            for j in range(n):
                s += k[i][j] * (ord(teks[p + j]) - ord("A"))
            hasil += chr(ord("A") + mod(s, 26))
    return hasil


# Hanya huruf A-Z, huruf besar, ditambah padding 'X' sampai kelipatan n
def bersihkan(t, n):
    s = "".join(c for c in t.upper() if "A" <= c <= "Z")
    while len(s) % n != 0:
        s += "X"
    return s


def cetak(nama, m):
    print(nama + ":")
    for r in m:
        print("  [" + "".join("%4d" % v for v in r) + " ]")


# ======================= BAGIAN: Demo =======================
def demo(judul, kunci, pesan):
    print("\n--- " + judul + " ---")
    cetak("Matriks kunci K", kunci)
    d = det(kunci)
    print("det(K) = " + str(d) + " -> mod 26 = " + str(mod(d, 26)) + ", invers det = " + str(invMod(d, 26)))
    inv = inversMatriks(kunci)
    cetak("Invers K^-1 (mod 26)", inv)
    p = bersihkan(pesan, len(kunci))
    c = proses(p, kunci)
    kembali = proses(c, inv)
    print("Plaintext  : " + p)
    print("Ciphertext : " + c)
    print("Dekripsi   : " + kembali + ("  (cocok)" if kembali == p else "  (TIDAK cocok)"))


def main():
    print("=== HILL CIPHER ===")
    demo("Kunci 2 x 2", [[3, 3], [2, 5]], "MATEMATIKA INFORMATIKA")
    demo("Kunci 3 x 3", [[6, 24, 1], [13, 16, 10], [20, 17, 15]], "UIN SYARIF HIDAYATULLAH")
    try:
        demo("Kunci tidak valid", [[2, 4], [1, 2]], "UJI")
    except ValueError as e:
        print("Galat: " + str(e))


if __name__ == "__main__":
    main()
