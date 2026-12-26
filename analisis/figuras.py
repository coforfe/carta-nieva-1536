"""Figuras de la página, a partir de las fotos de la BNE. Uso: python3 -I analisis/figuras.py ."""
import sys, re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path(sys.argv[1]); OUT = R/'docs/img'; sys.path.insert(0, str(R/'analisis')); import tabla_1536 as T
F = lambda n: ImageFont.truetype('/System/Library/Fonts/Supplemental/Georgia Bold.ttf', n); ROJO = (190, 20, 20)
A = Image.open(R/'datos/derivados/img40.jpeg').convert('RGB')
LIN = {1: (1170, 2335, 366, 352), 2: (1170, 2335, 440, 430), 9: (1190, 2290, 946, 926)}
TX = {int(l[:2]): l[3:].strip() for f in ('trabajo', 'reserva') for l in open(R/f'resultados/transcripcion_v1_{f}.txt') if l[0] != '#'}
ANCHO = {'l': 7, 'e': 12, 'a': 16, 'A': 22, 'm': 26, 'r': 12, 'f': 13, 'B': 18, 's': 13}
def signos(n):
    xa, xb, a, b = LIN[n]; W = xb-xa; h = 44; c = A.transform((W, 2*h), Image.AFFINE, (1, 0, xa, (b-a)/W, 1, a-h), Image.BICUBIC); g = c.convert('L').load(); sg = re.sub(r'[ |+]', '', TX[n])
    ink = [sum(g[x, y] < 120 for y in range(8, 80)) for x in range(W)]; tr, x = [], 0
    while x < W:
        if ink[x]:
            i = x
            while x < W and ink[x]: x += 1
            if sum(ink[i:x]) > 6: tr.append((i, x-1))
        x += 1
    # corta los trozos anchos en columnas y reparte por programación dinámica
    pt = []
    for i, j in tr:
        k = i
        while j-k > 14: k2 = min(range(k+6, min(k+13, j)), key=lambda q: ink[q]); pt.append((k, k2)); k = k2+1
        pt.append((k, j))
    N, M, INF = len(sg), len(pt), 1e18; C = [[INF]*(M+1) for _ in range(N+1)]; P = [[0]*(M+1) for _ in range(N+1)]; C[0][0] = 0
    for q in range(1, N+1):
        for e in range(q, M+1):
            for s in range(max(q-1, e-5), e):
                if C[q-1][s] < INF:
                    w = pt[e-1][1]-pt[s][0]+1; d = sum((pt[z+1][0]-pt[z][1]-1)**1.5 for z in range(s, e-1)); corte = sum(ink[pt[s][0]:pt[s][0]+1])*.5
                    v = C[q-1][s]+((w-ANCHO.get(sg[q-1], 17))/5)**2+d/3+corte
                    if v < C[q][e]: C[q][e], P[q][e] = v, s
    e, S = M, []
    for q in range(N, 0, -1): s = P[q][e]; S.append((q-1, pt[s][0], pt[e-1][1])); e = s
    return c, sg, S[::-1]
def valor(sg, q): return 'q' if sg[q] == 'e' and sg[q+1:q+2] == '2' else {'e': 's'}.get(sg[q], T.VALOR.get(sg[q]))
def linea(n, k=1.45, hasta=None):
    c, sg, S = signos(n); W = S[hasta][2]+8 if hasta else c.width; c = c.crop((0, 0, W, c.height)); c = c.resize((int(c.width*k), int(c.height*k)), Image.LANCZOS)
    D = Image.new('RGB', (c.width, c.height+42), 'white'); D.paste(c, (0, 0)); d = ImageDraw.Draw(D)
    for q, a, b in S[:hasta+1 if hasta else None]: d.text(((a+b)/2*k, c.height+18), valor(sg, q), fill=ROJO, font=F(26), anchor='mm')
    return D
if len(sys.argv) > 2:
    fs = [linea(n) for n in LIN]; D = Image.new('RGB', (max(f.width for f in fs), sum(f.height+10 for f in fs)), 'white'); y = 0
    for f in fs: D.paste(f, (0, y)); y += f.height+10
    D.save(sys.argv[2])
linea(1, 2.6, 28).save(OUT/'linea.jpg', quality=90)
a = A.crop((1150, 220, 2386, 1620)); d = ImageDraw.Draw(a); d.rectangle((10, 90, 1206, 172), outline=(200, 20, 20), width=4); a.save(OUT/'papel_en_cifra.jpg', quality=84); print(a.size)
# cartilla: renglones 1 y 2, y del 9 la b, la x y la f (esta, medida a mano)
hay = {}
for n in (1, 2, 9):
    c, sg, S = signos(n)
    for q, a, b in S:
        if n == 9 and q > 20: break
        k = 'Q' if sg[q] == 'e' and sg[q+1:q+2] == '2' else sg[q]; hay.setdefault(k, c.crop((max(0, a-3), 0, b+4, 88)))
# medidas a mano
for q, b in dict(t=(2000, 885, 2024, 973), y=(1926, 316, 1949, 404), e=(2073, 311, 2094, 399), f=(2028, 311, 2053, 399), s=(1515, 316, 1537, 404)).items(): hay[q] = A.crop(b)
E = [('a', 'q'), ('b', 'p'), ('c', 'o'), ('d', 'r'), ('e', 's'), ('f', 't'), ('g', 'u'), ('h', 'm'), ('i', 'l'), ('l', 'n'), ('m', 'a'), ('n', 'b'), ('o', 'c'), ('p', 'd'), ('q', 'Q'), ('r', 'f'), ('s', 'g'), ('s', 'e'), ('t', 'y'), ('u, v', '2'), ('x', 'B'), ('z', 'A')]
L, col = 110, 11; D = Image.new('RGB', (L*col, (L+36)*2), 'white'); d = ImageDraw.Draw(D)
for n, (v, q) in enumerate(E):
    x, y = n % col*L, n//col*(L+36); c = hay[q]; k = (L-10)/88; c = c.resize((int(c.width*k*1.1), int(c.height*k*1.1)), Image.LANCZOS).crop((0, 5, int(c.width*k*1.1), 5+L-10))
    D.paste(c, (x+(L-c.width)//2, y+5)); d.rectangle((x+2, y+2, x+L-3, y+L-3), outline=(200, 200, 200)); d.text((x+L/2, y+L+15), v, fill=ROJO, font=F(25), anchor='mm')
D.save(OUT/'cartilla.jpg', quality=90)
