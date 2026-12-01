"""Univers 3 à 8 de Kess Quiz (École, Espace, Safari, Globe-trotteur, Enquête, Flash actu), 3 variantes de décor chacun."""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from universes import W, H, SS, _grad, _glow, _ov, _put, _vignette, _margins

E = lambda d, x, y, r, c: d.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], fill=c)
L = lambda d, pts, c, w: d.line([(a * SS, b * SS) for a, b in pts], fill=c, width=int(w * SS), joint='curve')
P = lambda d, pts, c: d.polygon([(a * SS, b * SS) for a, b in pts], fill=c)
R = lambda d, x0, y0, x1, y1, c, r=0: d.rounded_rectangle([x0 * SS, y0 * SS, x1 * SS, y1 * SS], int(r * SS), fill=c)

def star(d, x, y, r, c):
    pts = [(x + (r if k % 2 == 0 else r * .45) * math.cos(math.pi / 5 * k - math.pi / 2), y + (r if k % 2 == 0 else r * .45) * math.sin(math.pi / 5 * k - math.pi / 2)) for k in range(10)]
    P(d, pts, c)

# ============================================================ ÉCOLE
def ecole_A(seed):  # tableau noir vert + craie
    rng = random.Random(seed); im = _grad([(0, (22, 70, 56)), (.5, (28, 92, 72)), (1, (20, 60, 50))])
    ov, d = _ov()
    R(d, 14, 14, W - 14, H - 14, (0, 0, 0, 0))
    d.rounded_rectangle([10 * SS, 10 * SS, (W - 10) * SS, (H - 10) * SS], 24 * SS, outline=(150, 100, 56, 255), width=18 * SS)
    for (x, y) in _margins(rng, 14, 60, 1850):
        t = rng.choice(['sum', 'pi', 'tri', 'sq', 'x'])
        c = (240, 240, 230, 200)
        if t == 'sum': L(d, [(x - 12, y), (x + 12, y)], c, 3); L(d, [(x, y - 12), (x, y + 12)], c, 3)
        elif t == 'pi': L(d, [(x - 14, y - 10), (x + 14, y - 10)], c, 3); L(d, [(x - 6, y - 10), (x - 8, y + 14)], c, 3); L(d, [(x + 6, y - 10), (x + 8, y + 14)], c, 3)
        elif t == 'tri': L(d, [(x - 16, y + 12), (x + 16, y + 12), (x, y - 14), (x - 16, y + 12)], c, 3)
        elif t == 'sq': L(d, [(x - 12, y - 12), (x + 12, y - 12), (x + 12, y + 12), (x - 12, y + 12), (x - 12, y - 12)], c, 3)
        else: L(d, [(x - 10, y - 10), (x + 10, y + 10)], c, 3); L(d, [(x + 10, y - 10), (x - 10, y + 10)], c, 3)
    R(d, 60, 1860, 360, 1880, (240, 232, 200, 255), 8); R(d, 700, 1865, 980, 1880, (255, 190, 70, 255), 6)
    _put(im, ov); _vignette(im, .4); return im

def ecole_B(seed):  # cahier à carreaux + spirale
    im = Image.new('RGBA', (W, H), (250, 246, 232, 255)); ov, d = _ov()
    for x in range(0, W, 46): L(d, [(x, 0), (x, H)], (120, 160, 220, 120), 2)
    for y in range(0, H, 46): L(d, [(0, y), (W, y)], (120, 160, 220, 120), 2)
    L(d, [(96, 0), (96, H)], (230, 80, 90, 200), 4)
    for y in range(90, H, 130): E(d, 40, y, 16, (60, 60, 90, 255)); E(d, 40, y, 7, (250, 246, 232, 255))
    rng = random.Random(seed)
    for (x, y) in _margins(rng, 10, 100, 1800):
        c = rng.choice([(255, 120, 60, 210), (60, 160, 255, 210), (80, 200, 120, 210)])
        L(d, [(x - 18, y + 8), (x - 6, y - 10), (x + 6, y + 8), (x + 18, y - 10)], c, 5)
    _put(im, ov); _vignette(im, .18); return im

def ecole_C(seed):  # salle de classe : fenêtre, ABC, murs jaune/bleu
    rng = random.Random(seed); im = _grad([(0, (255, 214, 120)), (.6, (255, 186, 90)), (1, (200, 120, 60))])
    ov, d = _ov()
    for k, ch in enumerate('ABC'): pass
    for (x, y, c) in [(80, 150, (230, 70, 80)), (960, 210, (60, 140, 255)), (70, 1700, (60, 190, 120)), (980, 1650, (230, 70, 80)), (110, 880, (60, 140, 255)), (950, 1000, (255, 255, 255))]:
        R(d, x - 44, y - 44, x + 44, y + 44, c + (255,), 14)
    for y in range(1790, H, 34): L(d, [(0, y), (W, y)], (150, 90, 40, 255), 3)
    R(d, 0, 1790, W, H, (176, 110, 56, 255))
    for x in range(0, W, 120): L(d, [(x, 1790), (x - 40, H)], (140, 84, 40, 255), 3)
    for (x, y) in _margins(rng, 20, 0, 1700):
        star(d, x, y, rng.randint(8, 16), (255, 255, 255, 200))
    _put(im, ov); _vignette(im, .3); return im

def acc_ecole(d, cx, cy, s, mood):  # lunettes rondes + petit crayon
    z = lambda *a: [int(v * 2) for v in a]
    for sx in (-1, 1):
        d.ellipse(z(cx + sx * 36 * s - 28 * s, cy - 6 * s, cx + sx * 36 * s + 28 * s, cy + 50 * s), outline=(60, 40, 20), width=int(6 * s * 2))
    d.line(z(cx - 8 * s, cy + 18 * s, cx + 8 * s, cy + 18 * s), fill=(60, 40, 20), width=int(6 * s * 2))
    d.polygon(z(cx + 70 * s, cy - 110 * s, cx + 96 * s, cy - 84 * s, cx + 40 * s, cy - 40 * s), fill=(255, 200, 40), outline=(110, 70, 10))
    d.polygon(z(cx + 40 * s, cy - 40 * s, cx + 52 * s, cy - 66 * s, cx + 64 * s, cy - 52 * s), fill=(255, 220, 190))

# ============================================================ ESPACE
def _stars(d, rng, n, ytop=0, ybot=H):
    for (x, y) in _margins(rng, n, ytop, ybot, avoid=(0, 0, 0, 0)):
        E(d, x, y, rng.choice([1.5, 2, 3]), (255, 255, 255, rng.choice([140, 200, 255])))

def espace_A(seed):  # nébuleuse + planète à anneaux
    rng = random.Random(seed); im = _grad([(0, (6, 4, 28)), (.5, (24, 10, 70)), (1, (8, 6, 36))])
    _glow(im, 200, 400, 600, (140, 60, 220), .5); _glow(im, 900, 1500, 650, (40, 120, 230), .45)
    ov, d = _ov(); _stars(d, rng, 90)
    cx, cy = 880, 170
    E(d, cx, cy, 90, (255, 170, 90, 255)); E(d, cx - 24, cy - 20, 34, (255, 210, 150, 255))
    d.arc([(cx - 170) * SS, (cy - 38) * SS, (cx + 170) * SS, (cy + 38) * SS], 0, 360, fill=(255, 230, 180, 230), width=8 * SS)
    E(d, 120, 1780, 60, (90, 210, 230, 255)); E(d, 100, 1762, 20, (170, 240, 250, 255))
    _put(im, ov, glow=3); _vignette(im, .4); return im

def espace_B(seed):  # hublot de station : cadre métal + vue sur la Terre
    rng = random.Random(seed); im = _grad([(0, (4, 6, 24)), (1, (6, 10, 40))])
    ov, d = _ov(); _stars(d, rng, 70)
    _glow(im, 540, 2250, 1100, (60, 150, 255), .9)
    d.ellipse([(-500) * SS, 1780 * SS, (W + 500) * SS, 3200 * SS], fill=(40, 110, 220, 255)); d.arc([(-500) * SS, 1780 * SS, (W + 500) * SS, 3200 * SS], 195, 345, fill=(160, 220, 255, 255), width=6 * SS)
    for (x, y, r) in [(250, 1900, 70), (620, 1960, 90), (880, 1870, 50)]: E(d, x, y, r, (240, 250, 255, 150))
    d.rounded_rectangle([6 * SS, 6 * SS, (W - 6) * SS, (H - 6) * SS], 70 * SS, outline=(120, 130, 150, 255), width=30 * SS)
    d.rounded_rectangle([34 * SS, 34 * SS, (W - 34) * SS, (H - 34) * SS], 50 * SS, outline=(70, 78, 98, 255), width=8 * SS)
    for (x, y) in [(40, 40), (W - 40, 40), (40, H - 40), (W - 40, H - 40), (W // 2, 24), (W // 2, H - 24)]: E(d, x, y, 12, (180, 190, 205, 255))
    _put(im, ov); _vignette(im, .35); return im

def espace_C(seed):  # champ d'étoiles en mouvement (vitesse lumière) + planètes
    rng = random.Random(seed); im = _grad([(0, (10, 0, 40)), (.5, (50, 6, 90)), (1, (10, 0, 40))])
    _glow(im, 540, 960, 700, (255, 80, 200), .3)
    ov, d = _ov()
    for _ in range(120):
        a = rng.random() * math.tau; r0 = rng.randint(250, 520); r1 = r0 + rng.randint(60, 360)
        c = rng.choice([(255, 255, 255, 220), (150, 220, 255, 220), (255, 160, 230, 220)])
        L(d, [(540 + r0 * math.cos(a), 960 + r0 * 1.7 * math.sin(a)), (540 + r1 * math.cos(a), 960 + r1 * 1.7 * math.sin(a))], c, rng.choice([2, 3, 4]))
    E(d, 90, 200, 50, (255, 130, 90, 255)); E(d, 990, 1730, 70, (110, 220, 200, 255)); E(d, 970, 1710, 22, (190, 250, 240, 255))
    _put(im, ov, glow=3); _vignette(im, .35); return im

def acc_espace(d, cx, cy, s, mood):  # casque d'astronaute (bulle) + antenne
    z = lambda *a: [int(v * 2) for v in a]
    d.ellipse(z(cx - 96 * s, cy - 84 * s, cx + 96 * s, cy + 100 * s), outline=(200, 230, 255), width=int(7 * s * 2))
    d.arc(z(cx - 80 * s, cy - 68 * s, cx + 80 * s, cy + 84 * s), 200, 260, fill=(255, 255, 255), width=int(6 * s * 2))
    d.rounded_rectangle(z(cx - 64 * s, cy + 98 * s, cx + 64 * s, cy + 116 * s), int(8 * s * 2), fill=(230, 235, 245), outline=(90, 100, 130), width=int(3 * s * 2))
    d.line(z(cx - 60 * s, cy - 74 * s, cx - 80 * s, cy - 120 * s), fill=(200, 230, 255), width=int(5 * s * 2)); d.ellipse(z(cx - 90 * s, cy - 134 * s, cx - 70 * s, cy - 114 * s), fill=(255, 90, 90))

# ============================================================ SAFARI
def safari_A(seed):  # savane coucher de soleil + acacia
    rng = random.Random(seed); im = _grad([(0, (255, 120, 70)), (.35, (255, 176, 80)), (.62, (230, 120, 60)), (1, (110, 50, 30))])
    _glow(im, 540, 560, 520, (255, 240, 170), .8)
    ov, d = _ov(); E(d, 540, 560, 130, (255, 246, 190, 255))
    P(d, [(0, 1560), (W, 1500), (W, H), (0, H)], (86, 40, 24, 255))
    for (x, h) in [(130, 440), (900, 360)]:
        L(d, [(x, 1540), (x + 10, 1540 - h)], (50, 24, 16, 255), 16)
        d.ellipse([(x - 150) * SS, (1540 - h - 40) * SS, (x + 170) * SS, (1540 - h + 40) * SS], fill=(50, 24, 16, 255))
    for k in range(7):  # oiseaux
        x, y = rng.randint(100, 980), rng.randint(120, 420); L(d, [(x - 14, y), (x, y - 8), (x + 14, y)], (60, 30, 20, 255), 3)
    _put(im, ov); _vignette(im, .4); return im

def safari_B(seed):  # jungle : grandes feuilles dans les coins
    rng = random.Random(seed); im = _grad([(0, (20, 110, 70)), (.5, (14, 84, 56)), (1, (8, 54, 40))])
    _glow(im, 540, 100, 700, (190, 255, 150), .35)
    ov, d = _ov()
    def leaf(x, y, a, l, c):
        w = l * .32; pts = []
        for t in np.linspace(0, math.pi, 14): pts.append((l / 2 * (1 - math.cos(t)), w * math.sin(t)))
        for t in np.linspace(math.pi, 0, 14): pts.append((l / 2 * (1 - math.cos(t)), -w * math.sin(t)))
        P(d, [(x + px * math.cos(a) - py * math.sin(a), y + px * math.sin(a) + py * math.cos(a)) for px, py in pts], c)
        L(d, [(x, y), (x + l * math.cos(a), y + l * math.sin(a))], (10, 60, 36, 255), 4)
    for (x, y, a) in [(0, 60, .6), (0, 420, .2), (W, 100, 2.5), (W, 500, 2.9), (0, 1500, -.5), (0, 1850, -.2), (W, 1550, -2.6), (W, 1860, -2.9), (300, 0, 1.3), (780, 0, 1.8)]:
        leaf(x, y, a, rng.randint(340, 520), rng.choice([(40, 170, 90, 255), (30, 140, 76, 255), (70, 200, 100, 255)]))
    _put(im, ov); _vignette(im, .45); return im

def safari_C(seed):  # dunes de sable + soleil + empreintes
    rng = random.Random(seed); im = _grad([(0, (120, 200, 240)), (.45, (250, 220, 150)), (1, (210, 150, 80))])
    ov, d = _ov(); E(d, 880, 220, 100, (255, 250, 200, 255))
    P(d, [(0, 1620)] + [(x, 1560 + 50 * math.sin(x / 150)) for x in range(0, W + 1, 40)] + [(W, H), (0, H)], (222, 170, 96, 255))
    P(d, [(0, 1740)] + [(x, 1700 + 40 * math.sin(x / 110 + 1)) for x in range(0, W + 1, 40)] + [(W, H), (0, H)], (196, 140, 76, 255))
    for k in range(8):
        x = 120 + k * 110; y = 1830 - (k % 2) * 26; E(d, x, y, 12, (150, 100, 50, 255)); [E(d, x + dx, y - 20, 5, (150, 100, 50, 255)) for dx in (-9, 0, 9)]
    _put(im, ov); _vignette(im, .25); return im

def acc_safari(d, cx, cy, s, mood):  # chapeau d'explorateur
    z = lambda *a: [int(v * 2) for v in a]
    d.ellipse(z(cx - 110 * s, cy - 72 * s, cx + 110 * s, cy - 24 * s), fill=(196, 150, 80), outline=(100, 66, 24), width=int(4 * s * 2))
    d.rounded_rectangle(z(cx - 62 * s, cy - 132 * s, cx + 62 * s, cy - 44 * s), int(26 * s * 2), fill=(214, 170, 96), outline=(100, 66, 24), width=int(4 * s * 2))
    d.rectangle(z(cx - 62 * s, cy - 70 * s, cx + 62 * s, cy - 52 * s), fill=(110, 70, 30))

# ============================================================ GLOBE-TROTTEUR
def globe_A(seed):  # carte du monde stylisée + itinéraires pointillés
    rng = random.Random(seed); im = _grad([(0, (30, 120, 200)), (1, (16, 80, 160))])
    ov, d = _ov()
    for (x, y, rx, ry) in [(220, 300, 200, 120), (820, 420, 230, 150), (150, 1450, 150, 200), (880, 1560, 190, 130), (520, 1780, 220, 70), (880, 150, 120, 60)]:
        d.ellipse([(x - rx) * SS, (y - ry) * SS, (x + rx) * SS, (y + ry) * SS], fill=(240, 220, 160, 255))
        d.ellipse([(x - rx + 30) * SS, (y - ry + 24) * SS, (x + rx - 40) * SS, (y + ry - 30) * SS], fill=(120, 190, 110, 255))
    for k in range(0, W, 60): L(d, [(k, 0), (k, H)], (255, 255, 255, 40), 2)
    for k in range(0, H, 60): L(d, [(0, k), (W, k)], (255, 255, 255, 40), 2)
    pts = [(120, 680), (330, 520), (610, 600), (860, 760), (900, 1100)]
    for a, b in zip(pts, pts[1:]):
        for t in np.linspace(0, 1, 14)[::2]:
            E(d, a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, 5, (255, 255, 255, 255))
    for (x, y) in pts: E(d, x, y, 14, (255, 80, 80, 255)); E(d, x, y, 6, (255, 255, 255, 255))
    _put(im, ov); _vignette(im, .35); return im

def globe_B(seed):  # ciel + nuages + montgolfière / avion en papier
    rng = random.Random(seed); im = _grad([(0, (70, 160, 245)), (.6, (150, 210, 255)), (1, (255, 230, 190))])
    ov, d = _ov()
    for (x, y, s) in [(140, 260, 1), (880, 160, 1.3), (900, 1700, 1.1), (160, 1650, 1.4), (820, 900, .8), (110, 1100, .9)]:
        for dx, dy, r in [(-50, 10, 44), (0, -10, 58), (54, 8, 46), (0, 22, 50)]: E(d, x + dx * s, y + dy * s, r * s, (255, 255, 255, 235))
    x, y = 860, 560
    E(d, x, y, 70, (255, 90, 90, 255)); P(d, [(x - 70, y), (x + 70, y), (x + 26, y + 118), (x - 26, y + 118)], (255, 90, 90, 255))
    for k in (-40, 0, 40): L(d, [(x + k, y - 66), (x + k * .4, y + 112)], (255, 220, 90, 255), 8)
    R(d, x - 26, y + 140, x + 26, y + 176, (150, 100, 56, 255), 6); L(d, [(x - 22, y + 114), (x - 20, y + 142)], (90, 60, 30, 255), 3); L(d, [(x + 22, y + 114), (x + 20, y + 142)], (90, 60, 30, 255), 3)
    _put(im, ov); _vignette(im, .15); return im

def globe_C(seed):  # tampons de passeport sur papier crème
    rng = random.Random(seed); im = _grad([(0, (246, 232, 200)), (1, (232, 214, 176))])
    ov, d = _ov()
    cols = [(200, 50, 60), (50, 90, 190), (40, 140, 90), (160, 60, 160)]
    for (x, y) in _margins(rng, 10, 40, 1880, avoid=(120, 960, 520, 1640)):
        c = rng.choice(cols); r = rng.randint(52, 80); a = rng.randint(0, 255)
        d.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], outline=c + (150,), width=6 * SS)
        d.ellipse([(x - r + 12) * SS, (y - r + 12) * SS, (x + r - 12) * SS, (y + r - 12) * SS], outline=c + (110,), width=3 * SS)
        star(d, x, y, r * .4, c + (150,))
    for y in range(200, H, 90): L(d, [(60, y), (W - 60, y)], (120, 100, 70, 40), 2)
    _put(im, ov); _vignette(im, .22); return im

def acc_globe(d, cx, cy, s, mood):  # casquette de voyageur bleue + badge avion
    z = lambda *a: [int(v * 2) for v in a]
    d.pieslice(z(cx - 72 * s, cy - 108 * s, cx + 72 * s, cy - 8 * s), 180, 360, fill=(40, 110, 210), outline=(20, 50, 110), width=int(4 * s * 2))
    d.rounded_rectangle(z(cx - 8 * s, cy - 36 * s, cx + 112 * s, cy - 16 * s), int(10 * s * 2), fill=(30, 90, 190), outline=(20, 50, 110), width=int(4 * s * 2))
    d.ellipse(z(cx - 16 * s, cy - 84 * s, cx + 16 * s, cy - 52 * s), fill=(255, 255, 255))
    d.polygon(z(cx - 10 * s, cy - 64 * s, cx + 10 * s, cy - 68 * s, cx + 2 * s, cy - 58 * s), fill=(40, 110, 210))

# ============================================================ ENQUÊTE
def enquete_A(seed):  # polar noir : projecteur sur mur sombre + pluie
    rng = random.Random(seed); im = _grad([(0, (18, 20, 34)), (1, (8, 8, 16))])
    _glow(im, 540, 900, 900, (255, 230, 150), .22)
    ov, d = _ov()
    P(d, [(500, 0), (580, 0), (1020, 1900), (60, 1900)], (255, 240, 180, 26))
    for _ in range(110):
        x, y = rng.randint(0, W), rng.randint(0, H); L(d, [(x, y), (x - 10, y + 36)], (180, 200, 230, 90), 2)
    for k in range(5): R(d, 40 + k * 60, 1700 - k * 90, 100 + k * 60, 1900, (6, 6, 12, 255))
    for k in range(5): R(d, 880 - k * 50, 1760 - k * 80, 940 - k * 50, 1900, (6, 6, 12, 255))
    for (x, y) in [(70, 1640), (900, 1590), (500, 1740)]: R(d, x, y, x + 14, y + 16, (255, 210, 90, 255))
    _put(im, ov); _vignette(im, .5); return im

def enquete_B(seed):  # mur d'enquête : photos épinglées + fils rouges
    rng = random.Random(seed); im = _grad([(0, (150, 100, 60)), (1, (116, 74, 44))])
    ov, d = _ov()
    for _ in range(300):
        x, y = rng.randint(0, W), rng.randint(0, H); E(d, x, y, rng.randint(2, 5), (90, 56, 30, 70))
    spots = [(90, 200), (900, 180), (110, 700), (930, 820), (120, 1250), (910, 1330), (200, 1740), (860, 1760)]
    for (x, y) in spots:
        a = rng.uniform(-.2, .2); R(d, x - 70, y - 82, x + 70, y + 82, (250, 246, 236, 255), 6); R(d, x - 56, y - 68, x + 56, y + 40, (80, 90, 110, 255), 4)
        E(d, x, y - 74, 9, (220, 40, 50, 255))
    for a, b in zip(spots, spots[1:] + spots[:1]): L(d, [(a[0], a[1] - 74), (b[0], b[1] - 74)], (220, 40, 50, 230), 4)
    _put(im, ov); _vignette(im, .4); return im

def enquete_C(seed):  # skyline nocturne + lune + brume
    rng = random.Random(seed); im = _grad([(0, (14, 18, 52)), (.5, (40, 40, 100)), (1, (10, 10, 30))])
    _glow(im, 820, 240, 380, (255, 244, 200), .6)
    ov, d = _ov(); E(d, 820, 240, 90, (255, 248, 214, 255))
    x = 0
    while x < W:
        w = rng.randint(70, 150); h = rng.randint(180, 520); R(d, x, 1500 - h + 400, x + w, H, (8, 8, 22, 255))
        for wy in range(1500 - h + 420, H - 30, 50):
            for wx in range(x + 14, x + w - 20, 34):
                if rng.random() < .35: R(d, wx, wy, wx + 14, wy + 22, (255, 214, 100, 255))
        x += w + rng.randint(0, 10)
    _put(im, ov); _vignette(im, .4); return im

def acc_enquete(d, cx, cy, s, mood):  # chapeau de détective + loupe
    z = lambda *a: [int(v * 2) for v in a]
    d.ellipse(z(cx - 104 * s, cy - 66 * s, cx + 104 * s, cy - 22 * s), fill=(110, 80, 52), outline=(50, 34, 20), width=int(4 * s * 2))
    d.rounded_rectangle(z(cx - 60 * s, cy - 126 * s, cx + 60 * s, cy - 40 * s), int(22 * s * 2), fill=(130, 96, 62), outline=(50, 34, 20), width=int(4 * s * 2))
    d.rectangle(z(cx - 60 * s, cy - 68 * s, cx + 60 * s, cy - 50 * s), fill=(40, 30, 28))
    d.ellipse(z(cx + 60 * s, cy + 40 * s, cx + 112 * s, cy + 92 * s), outline=(60, 40, 20), width=int(6 * s * 2), fill=(200, 230, 255))
    d.line(z(cx + 100 * s, cy + 84 * s, cx + 130 * s, cy + 116 * s), fill=(60, 40, 20), width=int(8 * s * 2))

# ============================================================ FLASH ACTU
def flash_A(seed):  # plateau JT : bleu/rouge, bandeau défilant en bas, barres diag
    rng = random.Random(seed); im = _grad([(0, (8, 24, 80)), (.6, (14, 40, 120)), (1, (8, 20, 64))])
    ov, d = _ov()
    P(d, [(0, 0), (380, 0), (0, 520)], (210, 30, 50, 255)); P(d, [(W, 1920), (W - 380, 1920), (W, 1400)], (210, 30, 50, 255))
    P(d, [(W, 0), (W - 220, 0), (W, 300)], (255, 255, 255, 60))
    R(d, 0, 1780, W, 1920, (10, 14, 40, 255)); R(d, 0, 1780, 250, 1920, (210, 30, 50, 255)); R(d, 20, 1812, 230, 1888, (255, 255, 255, 255), 8)
    for k in range(8): R(d, 280 + k * 100, 1824, 340 + k * 100, 1844, (255, 255, 255, 170), 4); R(d, 280 + k * 100, 1858, 380 + k * 100, 1868, (150, 170, 220, 170), 4)
    for (x, y) in _margins(rng, 14, 0, 1700): E(d, x, y, rng.choice([3, 5]), (255, 255, 255, 130))
    _put(im, ov); _vignette(im, .35); return im

def flash_B(seed):  # globe terrestre en filaire + ondes d'info
    rng = random.Random(seed); im = _grad([(0, (6, 16, 56)), (1, (4, 10, 34))])
    _glow(im, 540, 960, 700, (40, 120, 255), .35)
    ov, d = _ov(); cx, cy, R0 = 540, 960, 520
    for k in range(-4, 5): d.ellipse([(cx - R0 * math.cos(k * .35)) * SS, (cy - R0) * SS, (cx + R0 * math.cos(k * .35)) * SS, (cy + R0) * SS], outline=(80, 170, 255, 120), width=3 * SS)
    for k in range(-4, 5): w = R0 * math.cos(k * .3); d.ellipse([(cx - w) * SS, (cy + k * 110 - 30) * SS, (cx + w) * SS, (cy + k * 110 + 30) * SS], outline=(80, 170, 255, 90), width=2 * SS) if abs(k * 110) < R0 else None
    for r in (640, 760, 880): d.ellipse([(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS], outline=(255, 90, 110, 70), width=4 * SS)
    for (x, y) in _margins(rng, 20, 0, H, avoid=(0, 0, 0, 0)): E(d, x, y, 3, (160, 210, 255, 200))
    _put(im, ov, glow=3); _vignette(im, .4); return im

def flash_C(seed):  # alerte : bandes jaune/noir + points rouges
    rng = random.Random(seed); im = _grad([(0, (30, 8, 14)), (1, (50, 10, 20))])
    ov, d = _ov()
    for y in (0, 1850):
        R(d, 0, y, W, y + 70, (250, 200, 20, 255))
        for x in range(-100, W + 100, 90): P(d, [(x, y + 70), (x + 45, y + 70), (x + 100, y), (x + 55, y)], (20, 20, 20, 255))
    for k in range(6):
        r = 180 + k * 120; d.ellipse([(540 - r) * SS, (960 - r) * SS, (540 + r) * SS, (960 + r) * SS], outline=(255, 60, 70, max(20, 90 - k * 14)), width=6 * SS)
    for x in (50, W - 50):
        for y in (180, 1740): E(d, x, y, 22, (255, 60, 70, 255)); E(d, x, y, 9, (255, 220, 220, 255))
    _put(im, ov, glow=4); _vignette(im, .35); return im

def acc_flash(d, cx, cy, s, mood):  # micro de reporter + oreillette
    z = lambda *a: [int(v * 2) for v in a]
    d.line(z(cx + 70 * s, cy + 100 * s, cx + 52 * s, cy + 60 * s), fill=(40, 40, 50), width=int(9 * s * 2))
    d.ellipse(z(cx + 34 * s, cy + 30 * s, cx + 70 * s, cy + 66 * s), fill=(230, 40, 60), outline=(40, 40, 50), width=int(4 * s * 2))
    d.rounded_rectangle(z(cx - 90 * s, cy - 4 * s, cx - 62 * s, cy + 40 * s), int(10 * s * 2), fill=(40, 40, 50))
    d.ellipse(z(cx - 84 * s, cy + 6 * s, cx - 68 * s, cy + 22 * s), fill=(80, 200, 255))

CARD2 = {
    'ecole': dict(CARD_SH=(10, 50, 40), CARD_P1=(255, 200, 40), CARD_P2=(255, 232, 130), BAR_BG=(14, 50, 40)),
    'espace': dict(CARD_SH=(10, 6, 60), CARD_P1=(120, 90, 255), CARD_P2=(80, 220, 255), BAR_BG=(14, 8, 56)),
    'safari': dict(CARD_SH=(70, 30, 10), CARD_P1=(80, 170, 70), CARD_P2=(250, 190, 70), BAR_BG=(60, 26, 12)),
    'globe': dict(CARD_SH=(10, 40, 110), CARD_P1=(255, 120, 70), CARD_P2=(255, 190, 120), BAR_BG=(10, 50, 120)),
    'enquete': dict(CARD_SH=(20, 10, 10), CARD_P1=(220, 50, 60), CARD_P2=(250, 120, 110), BAR_BG=(24, 14, 20)),
    'flash': dict(CARD_SH=(6, 14, 60), CARD_P1=(220, 40, 60), CARD_P2=(255, 255, 255), BAR_BG=(8, 18, 70)),
}
UNIVERSES2 = {
    'ecole': dict(label='École', series='Kess à l\'école', variants={'A': ecole_A, 'B': ecole_B, 'C': ecole_C}, acc=acc_ecole),
    'espace': dict(label='Espace', series='Mission Kess', variants={'A': espace_A, 'B': espace_B, 'C': espace_C}, acc=acc_espace),
    'safari': dict(label='Safari', series='Kess Safari', variants={'A': safari_A, 'B': safari_B, 'C': safari_C}, acc=acc_safari),
    'globe': dict(label='Globe-trotteur', series='Kess Globe-trotteur', variants={'A': globe_A, 'B': globe_B, 'C': globe_C}, acc=acc_globe),
    'enquete': dict(label='Enquête', series='Kess enquête', variants={'A': enquete_A, 'B': enquete_B, 'C': enquete_C}, acc=acc_enquete),
    'flash': dict(label='Flash actu', series='Kess Flash', variants={'A': flash_A, 'B': flash_B, 'C': flash_C}, acc=acc_flash),
}
