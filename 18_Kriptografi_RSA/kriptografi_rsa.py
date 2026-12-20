"""
Kriptografi RSA
Mata kuliah : Matematika Informatika II
Cara jalan  : python kriptografi_rsa.py

Kunci publik (e, n) dan privat (d, n):
  n = p*q ; phi(n) = (p-1)(q-1) ; e*d = 1 (mod phi(n))
  enkripsi c = m^e mod n ; dekripsi m = c^d mod n
"""


# ======================= BAGIAN: FPB dengan algoritma Euclid =======================
def fpb(a, b):
    return a if b == 0 else fpb(b, a % b)


# ======================= BAGIAN: Euclid diperluas =======================
# Mengembalikan (g, x, y) dengan a*x + b*y = g; dipakai untuk mencari invers modular.
def euclidDiperluas(a, b):
    if b == 0:
        return (a, 1, 0)
    r = euclidDiperluas(b, a % b)
    return (r[0], r[2], r[1] - (a // b) * r[2])


# Invers modular: d sehingga e*d = 1 (mod m)
def inversModular(e, m):
    r = euclidDiperluas(e, m)
    return ((r[1] % m) + m) % m


# ======================= BAGIAN: Eksponensiasi cepat =======================
# Square and multiply: menghitung a^b mod m tanpa membuat bilangan raksasa.
def modPangkat(a, b, m):
    hasil = 1
    a %= m
    while b > 0:
        if (b & 1) == 1:
            hasil = hasil * a % m
        a = a * a % m
        b >>= 1
    return hasil


# ======================= BAGIAN: Program utama =======================
def main():
    p, q = 61, 53
    n = p * q
    phi = (p - 1) * (q - 1)
    e = 17
    print("=== Pembangkitan Kunci ===")
    print("p = %d, q = %d\nn = p*q = %d\nphi(n) = (p-1)(q-1) = %d" % (p, q, n, phi))
    print("FPB(e, phi) = " + str(fpb(e, phi)) + " (harus 1)")
    eu = euclidDiperluas(e, phi)
    print("Euclid diperluas: %d*(%d) + %d*(%d) = %d" % (e, eu[1], phi, eu[2], eu[0]))
    d = inversModular(e, phi)
    print("d = e^-1 mod phi = %d  (cek: e*d mod phi = %d)" % (d, e * d % phi))
    print("Kunci publik (e, n) = (%d, %d) | Kunci privat (d, n) = (%d, %d)" % (e, n, d, n))

    print("\n=== Enkripsi dan Dekripsi per Karakter (kode ASCII) ===")
    pesan = "UINJKT"
    print("%-6s %6s %8s %8s %-6s" % ("Huruf", "m", "c=m^e", "m'=c^d", "Hasil"))
    pulih = ""
    for ch in pesan:
        m = ord(ch)
        c = modPangkat(m, e, n)
        m2 = modPangkat(c, d, n)
        pulih += chr(m2)
        print("%-6s %6d %8d %8d %-6s" % (ch, m, c, m2, chr(m2)))
    print("Pesan asli  : " + pesan)
    print("Pesan pulih : " + pulih)

    print("\n=== Demo bilangan besar (integer Python tanpa batas) ===")
    P, Q = 1000000007, 998244353
    N = P * Q
    PHI = (P - 1) * (Q - 1)
    E = 65537
    D = pow(E, -1, PHI)
    M = 123456789012345
    C = pow(M, E, N)
    print("n = " + str(N))
    print("e = " + str(E))
    print("d = " + str(D))
    print("Pesan m = " + str(M))
    print("Cipher c = " + str(C))
    print("Dekripsi = " + str(pow(C, D, N)))


if __name__ == "__main__":
    main()
