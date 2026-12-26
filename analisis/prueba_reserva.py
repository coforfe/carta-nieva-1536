"""Prueba 1: la tabla cerrada, sin cambios, en los renglones apartados. Uso: python3 -I analisis/prueba_reserva.py .
Naturalidad por cuartetos de letras del Quijote contra 1.000 tablas barajadas, y palabras del Quijote reconocidas."""
import sys, re, random, json, math, unicodedata
from collections import Counter
from pathlib import Path
R = Path(sys.argv[1]); sys.path.insert(0, str(R/'analisis')); import tabla_1536 as T
def lim(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower().replace('ñ', '\1')) if c.isalpha() or c == '\1').replace('\1', 'nn').replace('v', 'u').replace('j', 'i')
Q = (R/'datos/referencia/pg2000_es_quijote.txt').read_text(encoding='utf8'); W = Counter(lim(w) for w in re.findall(r'\w+', Q)); W.pop('', None)
q = lim(Q); G = Counter(q[i:i+4] for i in range(len(q)-3)); G3 = Counter(q[i:i+3] for i in range(len(q)-2))
def nat(s): return sum(math.log10((G[s[i:i+4]]+.1)/(G3[s[i:i+3]]+3)) for i in range(len(s)-3))/max(1, len(s)-3)
L = [l.rstrip('\n').split(' ', 1)[1] for l in open(R/'resultados/transcripcion_v1_reserva.txt', encoding='utf8') if l[0] != '#']
J = re.sub(r'[^a-zA-Z0-9]', '', ''.join(L)); sin = Counter(c for c in J if c not in T.VALOR and c != 'e')
def parte(s, m=12):  # reparte el texto seguido en palabras del Quijote (3 veces o más) y dice qué parte de las letras queda cubierta
    b = [0]*(len(s)+1)
    for i in range(1, len(s)+1): b[i] = max([b[i-1]]+[b[j]+i-j for j in range(max(0, i-m), i-3) if W[s[j:i]] >= 3])
    return b[-1]/len(s)
val = lim(T.leer(J)); n, p = nat(val), parte(val); rng = random.Random(20360001); K = list(T.VALOR); B, P = [], []
for _ in range(1000):
    v = list(T.VALOR.values()); rng.shuffle(v); x = lim(T.leer(J, dict(zip(K, v)))); B.append(nat(x)); P.append(parte(x))
C = [q[i:i+len(J)] for i in (rng.randrange(len(q)-len(J)) for _ in range(200))]
res = dict(signos=len(J), sin_valor=dict(sin), naturalidad=round(n, 3), barajadas_mejor=round(max(B), 3), control_quijote=[round(min(map(nat, C)), 3), round(max(map(nat, C)), 3)],
 letras_en_palabras=round(p, 3), barajadas_palabras_mejor=round(max(P), 3), control_palabras=[round(min(map(parte, C)), 3), round(max(map(parte, C)), 3)])
(R/'resultados/prueba1_reserva.json').write_text(json.dumps(res, ensure_ascii=False, indent=1)+'\n', encoding='utf8'); print(res)
