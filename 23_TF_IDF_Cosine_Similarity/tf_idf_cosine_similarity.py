"""
TF-IDF dan Cosine Similarity
Mata kuliah : Matematika Informatika II
Cara jalan  : python tf_idf_cosine_similarity.py

  TF(t,d)  = jumlah kata t di dokumen d / jumlah kata di d
  IDF(t)   = ln(N / df(t)) + 1
  TF-IDF   = TF * IDF
  cos(a,b) = (a . b) / (|a| |b|)
"""
import math

DOKUMEN = [
    "belajar java dasar pemrograman",
    "belajar python untuk analisis data",
    "pemrograman java berorientasi objek",
    "analisis data dengan statistik dan python",
]
QUERY = "belajar pemrograman java"


# ======================= BAGIAN: Tokenisasi =======================
def token(s):
    return s.lower().split()


# ======================= BAGIAN: TF dan IDF =======================
def tf(dok, kata):
    return dok.count(kata) / len(dok)


def idf(korpus, kata):
    df = sum(1 for d in korpus if kata in d)
    if df == 0:
        return 0.0
    return math.log(len(korpus) / df) + 1.0


# ======================= BAGIAN: Kemiripan kosinus =======================
def kosinus(a, b):
    dot = na = nb = 0.0
    for i in range(len(a)):
        dot += a[i] * b[i]
        na += a[i] * a[i]
        nb += b[i] * b[i]
    if na == 0 or nb == 0:
        return 0.0
    return dot / (math.sqrt(na) * math.sqrt(nb))


# ======================= BAGIAN: Program utama =======================
def main():
    korpus = [token(d) for d in DOKUMEN]

    # Kosakata (terurut)
    kata = sorted(set(w for d in korpus for w in d))

    print("=== TF-IDF DAN COSINE SIMILARITY ===")
    for i in range(len(DOKUMEN)):
        print("D" + str(i + 1) + ": " + DOKUMEN[i])
    print("Query: " + QUERY)

    print("\nTabel IDF")
    print("%-14s %4s %8s" % ("Kata", "df", "IDF"))
    for w in kata:
        df = sum(1 for d in korpus if w in d)
        print("%-14s %4d %8.4f" % (w, df, idf(korpus, w)))

    # Matriks TF-IDF dokumen
    tfidf = [[0.0] * len(kata) for _ in DOKUMEN]
    print("\nMatriks TF-IDF")
    print("%-14s" % "Kata", end="")
    for i in range(len(DOKUMEN)):
        print("%9s" % ("D" + str(i + 1)), end="")
    print("%9s" % "Query")

    q = token(QUERY)
    vq = [0.0] * len(kata)
    for j in range(len(kata)):
        w = kata[j]
        id_ = idf(korpus, w)
        for i in range(len(DOKUMEN)):
            tfidf[i][j] = tf(korpus[i], w) * id_
        vq[j] = tf(q, w) * id_
    for j in range(len(kata)):
        print("%-14s" % kata[j], end="")
        for i in range(len(DOKUMEN)):
            print("%9.4f" % tfidf[i][j], end="")
        print("%9.4f" % vq[j])

    # Kemiripan kosinus query terhadap tiap dokumen
    skor = [kosinus(tfidf[i], vq) for i in range(len(DOKUMEN))]
    urut = sorted(range(len(DOKUMEN)), key=lambda i: -skor[i])
    print("\nPeringkat dokumen untuk query \"" + QUERY + "\"")
    print("%-6s %-10s %s" % ("Rank", "Cosine", "Dokumen"))
    for r in range(len(urut)):
        print("%-6d %-10.4f D%d: %s" % (r + 1, skor[urut[r]], urut[r] + 1, DOKUMEN[urut[r]]))


if __name__ == "__main__":
    main()
