"""Figura de las 13 palabras que pidió revisar Cyphersolver (issue 4272), a partir de la foto 40 de la BNE.
Uso: python3 -I analisis/figura_revision_13.py ."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path(sys.argv[1]); A = Image.open(R/'datos/derivados/img40.jpeg').convert('RGB')
F = lambda n: ImageFont.truetype('/System/Library/Fonts/Supplemental/Georgia.ttf', n)
# (palabra, renglón, recortes en la foto, signos, lo que dicen, lo esperado)
P = [('muoha', 1, [(1165, 320, 1290, 395)], 'a2cmq', 'muoha', 'mucha'),
     ('llamr', 3, [(2175, 470, 2330, 545)], 'qnnqaf', 'allamr', 'a llamar'),
     ('genral', 4, [(2050, 540, 2185, 605)], 'usbfqn', 'genral', 'general'),
     ('dor', 5, [(1765, 610, 2000, 690)], 'rcf', 'dor', 'por'),
     ('certficado', 6, [(1890, 662, 2150, 752)], 'osfytloqrc', 'certficado', 'certificado'),
     ('cfrecido', '6-7', [(2205, 670, 2330, 745), (1170, 730, 1250, 795)], 'qotfs olrc', 'acfre cido', 'a ofrecido'),
     ('tomse', 8, [(2195, 830, 2320, 895)], 'ycags', 'tomse', 'tome / tomase'),
     ('mqui', 9, [(1975, 885, 2200, 965)], 'ae2l', 'mqui', 'aqui'),
     ('trenueua', 11, [(1840, 1075, 2045, 1145)], 'yfs b2s 2q', 'tre nue ua', 'trae nueua'),
     ('m', 12, [(1185, 1145, 1420, 1215)], 'ayc', 'mto', 'a to(mado)'),
     ('ginba', 12, [(1860, 1150, 2030, 1220)], 'qulbpq', 'aginba', 'a Ginebra'),
     ('gerr', 13, [(1190, 1225, 1355, 1290)], 'usff', 'gerr', 'guerra'),
     ('sennria', 14, [(2110, 1325, 2255, 1402)], 'gsbbflq', 'sennria', 'sennoria')]
K, H = 2, 170; filas = []
for w, n, cajas, sg, dice, quiere in P:
    trozos = [A.crop(c) for c in cajas]; tr = [t.resize((t.width*K, t.height*K), Image.LANCZOS) for t in trozos]
    W = sum(t.width for t in tr)+20*(len(tr)-1); im = Image.new('RGB', (W, max(t.height for t in tr)), 'white'); x = 0
    for t in tr: im.paste(t, (x, 0)); x += t.width+20
    filas.append((w, n, im, sg, dice, quiere))
ANCHO = 1500; L = Image.new('RGB', (ANCHO, 70+len(filas)*H), 'white'); d = ImageDraw.Draw(L)
d.text((20, 18), 'Nieva 1536, f. 36r: las 13 palabras revisadas (foto BNE Mss/1757, img. 40, ×2)', fill=(0, 0, 0), font=F(30))
for i, (w, n, im, sg, dice, quiere) in enumerate(filas):
    y = 70+i*H; im.thumbnail((620, H-20)); L.paste(im, (20, y+5))
    d.text((680, y+20), f'r. {n}   signos: {sg}', fill=(0, 0, 0), font=F(26))
    d.text((680, y+62), f'la clave da «{dice}»; se esperaba «{quiere}»', fill=(0, 0, 0), font=F(26))
    d.text((680, y+104), 'signos claros: error del papel', fill=(190, 20, 20), font=F(26))
    d.line((20, y+H-2, ANCHO-20, y+H-2), fill=(200, 200, 200))
L.save(R/'docs/img/revision_13_palabras.jpg', quality=85); print(L.size)
