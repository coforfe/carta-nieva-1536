"""Escribe en los README y las lecturas la clave y el texto, entre sus marcas <!-- … -->. Comprueba antes la lectura contra la salida de la clave.
Uso: python3 -I analisis/generar_textos.py ."""
import sys, re, unicodedata, difflib, importlib.util
from pathlib import Path
from collections import Counter
R = Path(sys.argv[1])
def mod(n): s = importlib.util.spec_from_file_location(n, R/f"analisis/{n}.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
T, L = mod("tabla_1536"), mod("texto_lectura")
lin = [l.split(" ", 1) for f in ("trabajo", "reserva") for l in (R/f"resultados/transcripcion_v1_{f}.txt").read_text(encoding="utf8").splitlines() if l[0] != "#"]
(R/"resultados/edicion_v1.txt").write_text("# Lo que da la clave, línea a línea (f. 36r)\n"+"".join(f"{n} {T.leer(t)}\n" for n, t in lin), encoding="utf8")
def let(x): return "".join(c for c in unicodedata.normalize("NFD", x.lower().replace("ñ", "nn").replace("ç", "c")) if c.isalpha())
a = let("".join(T.leer(t) for _, t in lin)); b = let(re.sub(r"\[[^\]]*\]", "", " ".join(x for x, _ in L.P)))
dif = [(a[max(0, i-3):i]+"·"+a[i:j], b[m:n]) for o, i, j, m, n in difflib.SequenceMatcher(None, a, b, False).get_opcodes() if o != "equal"]
print(len(a), "letras; diferencias clave/lectura:", dif)
S = re.sub(r"[^a-zA-Z0-9]", "", "".join(t for _, t in lin)); S = re.sub("e(?=2)", "Q", S); N = Counter(S); tot = len(S); print(tot, "signos,", len(N)-1, "formas")
FORMA = {"q": ("q", "q"), "p": ("p", "p"), "o": ("o", "o"), "r": ("r", "r"), "s": ("una s alta, parecida a un 8", "a tall s, like an 8"), "t": ("t", "t"), "u": ("u", "u"), "m": ("m", "m"), "l": ("i alta", "a tall i"), "n": ("n", "n"), "a": ("a", "a"), "b": ("un 6", "a 6"),
 "c": ("c", "c"), "d": ("una theta, ϑ", "a theta, ϑ"), "Q": ("e, delante de u", "e, before u"), "f": ("f", "f"), "g": ("g", "g"), "e": ("e, en los demás sitios", "e, elsewhere"), "y": ("y", "y"), "2": ("un 2", "a 2"), "B": ("un 6 cruzado", "a crossed 6"), "A": ("una c con dos rayas a la derecha", "a c with two strokes to its right")}
V = {**T.VALOR, "Q": "q", "e": "s"}; assert set(N) <= set(V)
def clave(e):
    t = lambda x, y: x if e else y; nom = {"i": "i, y", "c": "c, ç", "u": "u, v"}
    return f'''## {t("La clave y el sistema de cifrado", "The key and the cipher system")}

{t("**Qué sistema es.** Una **sustitución simple**: cada letra se cambia por otra letra o por un número, siempre los mismos. No hay sílabas ni palabras con signo propio, y las palabras van casi siempre separadas. Es de las cifras más fáciles de esta serie.", "**What system it is.** A **simple substitution**: each letter is replaced by another letter or a number, always the same ones. There are no syllables and no words with a sign of their own, and the words are nearly always kept apart. It is one of the easiest ciphers of this series.")}

{t("**Cuál es la clave.** Es una tabla de equivalencias, no una palabra secreta. No la hemos encontrado escrita: está **reconstruida** con el propio papel. Casi toda es el abecedario corrido por tramos: de la m a la s se escribe de la a a la g; de la d a la g, de la r a la u; y a, b, c son q, p, o.", "**What the key is.** It is a table of equivalences, not a secret word. We have not found it written down: it was **reconstructed** from the paper itself. Most of it is the alphabet shifted in blocks: m to s are written a to g; d to g are written r to u; and a, b, c are q, p, o.")}

| {t("Letra", "Letter")} | {t("Se escribe", "Is written")} | {t("Veces", "Times")} |
|:---:|:---|:---:|
{chr(10).join(f"| **{nom.get(V[q], V[q])}** | {FORMA[q][0 if e else 1]} | {N[q]} |" for q in sorted(V, key=lambda q: (V[q], -N[q])))}

![{t("Cartilla con una foto de cada signo y, debajo en rojo, la letra que vale", "Chart with a photo of each sign and, below in red, the letter it stands for")}](docs/img/cartilla.jpg)

*{t("Un ejemplo de cada signo. Fotos: Biblioteca Nacional de España, Mss/1757, f. 36r, CC BY 4.0; recortadas y ampliadas.", "One example of each sign. Photos: Biblioteca Nacional de España, Mss/1757, f. 36r, CC BY 4.0; cropped and enlarged.")}*

{t("**La «e» tiene dos valores.** Delante de «2» vale q («que», «duque»); en los demás sitios vale s, igual que la g.", "**The “e” has two values.** Before “2” it is q (“que”, “duque”); elsewhere it is s, like the g.")}

![{t("Un renglón en cifra y, debajo de cada signo, su letra: mucha duda se pone en que iremos", "A line of cipher with its letter below each sign: mucha duda se pone en que iremos")}](docs/img/linea.jpg)

*{t("El principio del papel: «Mucha duda se pone en que iremos…». Foto: Biblioteca Nacional de España, Mss/1757, CC BY 4.0; recortada y con los valores añadidos.", "The beginning of the paper: “There is much doubt that we shall go…”. Photo: Biblioteca Nacional de España, Mss/1757, CC BY 4.0; cropped, with the values added.")}*

{t("**Cuánta seguridad hay.** La tabla se cerró con once renglones y leyó los otros cinco sin cambiar nada. La x y la z salen dos y cuatro veces.", "**How certain it is.** The table was closed with eleven lines and read the other five without any change. The x and the z occur a few times each.").replace("dos y cuatro veces", f"{N['B']} y {N['A']} veces").replace("a few times each", f"{N['B']} and {N['A']} times")}
'''
c = lambda e: L.CLARO[0 if e else 1]
def tabla(e): return ("| Español | Inglés |" if e else "| Spanish | English |")+"\n|:---|:---|\n| **En cifra** | **In cipher** |\n"+"".join(f"| {x} | {y} |\n" for x, y in L.P)+f"| **Sin cifra** | **In clear** |\n| {L.CLARO[0]} | {L.CLARO[1]} |\n"
def solo(e): i = 0 if e else 1; return ("**En cifra**" if e else "**In cipher**")+"\n\n"+"\n\n".join(p[i] for p in L.P)+"\n\n"+("**Sin cifra**" if e else "**In clear**")+"\n\n"+L.CLARO[i]+"\n"
B = {"README.es.md": dict(clave=clave(True), texto=tabla(True)), "README.md": dict(clave=clave(False), texto=tabla(False)), "lectura_carta_nieva_1536.md": dict(texto=solo(True)), "lectura_carta_nieva_1536.en.md": dict(texto=solo(False))}
for f, d in B.items():
    p = R/f
    if not p.exists(): continue
    s = p.read_text(encoding="utf8")
    for m, x in d.items(): i, j = f"<!-- {m} -->", f"<!-- /{m} -->"; assert s.count(i) == s.count(j) == 1, (f, m); s = s[:s.index(i)+len(i)]+"\n"+x+"\n"+s[s.index(j):]
    p.write_text(s, encoding="utf8"); print(f, "escrito")
