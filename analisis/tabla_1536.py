"""Tabla cerrada (v1) de la cifra del conde de Nieva, 1536. Sacada SOLO de los renglones 1-11 del f. 36r.
«e» vale q delante de «2» y s en los demás casos. Uso: python3 -I analisis/tabla_1536.py resultados/<transcripción>"""
import sys, re
VALOR = dict(zip("q p o r s t u m l n a b c d f g y 2 B A".split(), "a b c d e f g h i l m n o p r s t u x z".split()))
def leer(t, V=VALOR):
    t = re.sub(r"e(?=\s*2)", "Q", t).replace("e", "S"); W = {**V, "Q": "q", "S": V["g"]}
    return "".join(W.get(c, c if c in " |+" else "?") for c in t)
if __name__ == "__main__":
    for l in open(sys.argv[1], encoding="utf8"):
        if l[0] != "#": n, t = l.rstrip("\n").split(" ", 1); print(n, leer(t))
