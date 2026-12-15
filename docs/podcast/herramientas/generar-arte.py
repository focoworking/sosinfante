#!/usr/bin/env python3
"""Arte del podcast «Adulto Protector» (Focow para SOS Infante).

Concepto visual «círculo protector»: un punto blanco (el niño) rodeado de anillos
(los adultos que miran). Sin rostros ni figuras de menores, reales o generados.
Uso: python3 generar-arte.py <repo> <carpeta salida>
"""
import json, os, sys, textwrap, subprocess
from PIL import Image, ImageDraw, ImageFont

ROOT, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
DARK = (15, 42, 51); TEAL = (30, 181, 196); WHITE = (255, 255, 255); SOFT = (159, 201, 208)
FD = '/usr/share/fonts/opentype/inter/'
def font(w, s): return ImageFont.truetype(FD + {'black': 'Inter-Black.otf', 'bold': 'Inter-Bold.otf', 'semi': 'Inter-SemiBold.otf', 'reg': 'Inter-Regular.otf'}[w], s)


def mix(a, b, t): return tuple(int(a[i] * (1 - t) + b[i] * t) for i in range(3))


def rings(d, cx, cy, r, dot=True):
    """Ondas finas que se desvanecen hacia fuera: un latido que irradia (nunca una diana)."""
    n = 5
    for k in range(n):
        rr = r * (0.28 + 0.72 * k / (n - 1))
        w = max(2, int(r * (0.022 - 0.003 * k)))
        col = mix(TEAL, DARK, 0.12 + 0.17 * k)
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=col, width=w)
    rr = r * 0.17; d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=mix(TEAL, DARK, 0.55))
    if dot:
        rr = r * 0.075; d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=WHITE)


def cover(size=3000, num=None, title=None):
    im = Image.new('RGB', (size, size), DARK); d = ImageDraw.Draw(im); u = size / 3000
    rings(d, 2120 * u, 980 * u, 820 * u)
    if num is not None:
        d.text((150 * u, 330 * u), f'{num:02d}', font=font('black', int(620 * u)), fill=WHITE)
        d.text((165 * u, 1010 * u), 'TRÁILER' if num == 0 else 'EPISODIO', font=font('bold', int(90 * u)), fill=TEAL)
        d.text((165 * u, 1140 * u), 'T1 · #TienesQueCreerme', font=font('semi', int(72 * u)), fill=WHITE)
    d.rectangle([0, 0, size, 70 * u], fill=TEAL)
    d.text((160 * u, 200 * u), 'PODCAST', font=font('bold', int(96 * u)), fill=TEAL)
    y = 1880 * u if num is None else 1700 * u
    d.text((150 * u, y), 'ADULTO', font=font('black', int(360 * u)), fill=WHITE)
    d.text((150 * u, y + 370 * u), 'PROTECTOR', font=font('black', int(360 * u)), fill=WHITE)
    if title:
        lines = textwrap.wrap(title, 30)[:2]
        for i, l in enumerate(lines):
            d.text((160 * u, y + 820 * u + i * 115 * u), l, font=font('semi', int(100 * u)), fill=TEAL)
    else:
        d.text((160 * u, y + 800 * u), 'SOS INFANTE', font=font('bold', int(118 * u)), fill=TEAL)
    return im


def wide(w=1280, h=720, sub='Prevención de la violencia infantil · Podcast de SOS Infante'):
    im = Image.new('RGB', (w, h), DARK); d = ImageDraw.Draw(im); u = h / 720
    rings(d, w - 250 * u, h / 2, 270 * u)
    d.rectangle([0, 0, w, 14 * u], fill=TEAL)
    d.text((70 * u, 90 * u), 'PODCAST', font=font('bold', int(30 * u)), fill=TEAL)
    d.text((64 * u, 190 * u), 'ADULTO', font=font('black', int(112 * u)), fill=WHITE)
    d.text((64 * u, 315 * u), 'PROTECTOR', font=font('black', int(112 * u)), fill=WHITE)
    for i, l in enumerate(textwrap.wrap(sub, 38)):
        d.text((70 * u, 480 * u + i * 44 * u), l, font=font('semi', int(32 * u)), fill=SOFT)
    d.text((70 * u, h - 70 * u), 'Producción: Focow', font=font('reg', int(22 * u)), fill=SOFT)
    return im


def vertical(clip='«El peligro no toca el timbre. Ya está dentro.»', ep='Episodio 01 · El peligro no toca el timbre', W=1080, H=1920):
    im = Image.new('RGB', (W, H), DARK); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 16], fill=TEAL)
    rings(d, W / 2, 470, 330)
    d.text((80, 900), 'ADULTO PROTECTOR', font=font('black', 74), fill=WHITE)
    d.text((82, 990), 'PODCAST · SOS INFANTE', font=font('bold', 34), fill=TEAL)
    y = 1100
    for l in textwrap.wrap(clip, 24)[:5]:
        d.text((80, y), l, font=font('bold', 64), fill=WHITE); y += 82
    # franja reservada a la onda de audio (y 1500-1680) y pie
    d.text((80, 1720), ep, font=font('semi', 34), fill=SOFT)
    d.text((80, 1770), 'Escucha completo en Spotify y YouTube', font=font('reg', 32), fill=SOFT)
    d.text((80, 1820), 'Riesgo inmediato: 911 (EE. UU. / Venezuela) · ECU 911', font=font('reg', 28), fill=TEAL)
    return im


eps = json.load(open(os.path.join(ROOT, 'docs/podcast/episodios.json'), encoding='utf8'))['episodios']
cover().save(os.path.join(OUT, 'portada-show-3000.jpg'), quality=90, optimize=True)
cover(1400).save(os.path.join(OUT, 'portada-show-1400.jpg'), quality=90, optimize=True)
wide().save(os.path.join(OUT, 'youtube-imagen-fija-1280x720.jpg'), quality=92)
wide(1920, 1080).save(os.path.join(OUT, 'youtube-banner-lista-1920x1080.jpg'), quality=92)
os.makedirs(os.path.join(OUT, 'episodios'), exist_ok=True)
for e in eps:
    h1 = open(os.path.join(ROOT, 'docs/podcast', e['archivo']), encoding='utf8').readline()
    t = h1.split('·', 1)[1].strip().replace('Tráiler — ', '')
    cover(3000, e['episodio'], t).save(os.path.join(OUT, 'episodios', f"T01E{e['episodio']:02d}-arte-3000.jpg"), quality=88, optimize=True)
vertical().save(os.path.join(OUT, 'audiograma-plantilla-1080x1920.png'))
print('arte listo')
