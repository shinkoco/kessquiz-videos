"""Univers de Kess Quiz : décor procédural (100 % dessiné en code, aucune image externe).
Chaque variante = fond 1080x1920 + palette des cartes. Le contenu (réduit à 86 %) reste centré, donc
le décor vit dans les marges, le haut et le bas.  Usage : u=get('arcade','A'); u['bg'](seed) -> Image RGBA."""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1080, 1920
SS = 2  # supersampling du décor


def _grad(stops):
    ys = np.linspace(0, 1, H)
    ps = np.array([p for p, _ in stops]); cs = np.array([c for _, c in stops], float)
    col = np.stack([np.interp(ys, ps, cs[:, k]) for k in range(3)], 1)
    arr = np.repeat(col[:, None, :], W, 1).astype(np.uint8)
    return Image.fromarray(arr, 'RGB').convert('RGBA')


def _glow(im, x, y, r, col, a=0.8):
    x0, y0, x1, y1 = int(max(0, x - r)), int(max(0, y - r)), int(min(W, x + r)), int(min(H, y + r))
    if x1 <= x0 or y1 <= y0:
        return
    yy, xx = np.ogrid[y0:y1, x0:x1]
    d = np.sqrt((xx - x) ** 2 + (yy - y) ** 2) / r
    al = (np.clip(1 - d, 0, 1) ** 2 * a * 255).astype(np.uint8)
    lay = np.zeros((y1 - y0, x1 - x0, 4), np.uint8)
    lay[..., 0], lay[..., 1], lay[..., 2], lay[..., 3] = col[0], col[1], col[2], al
    im.alpha_composite(Image.fromarray(lay, 'RGBA'), (x0, y0))


def _ov():
    ov = Image.new('RGBA', (W * SS, H * SS), (0, 0, 0, 0)); return ov, ImageDraw.Draw(ov)


def _put(im, ov, glow=0):
    """Pose l'overlay (supersamplé) sur le fond, avec un halo néon optionnel."""
    o = ov.resize((W, H), Image.LANCZOS)
    if glow:
        g = o.filter(ImageFilter.GaussianBlur(glow)); im.alpha_composite(g); im.alpha_composite(g)
    im.alpha_composite(o)


def _vignette(im, strength=0.55):
    yy, xx = np.ogrid[:H, :W]
    d = np.sqrt(((xx - W / 2) / (W * .75)) ** 2 + ((yy - H / 2) / (H * .72)) ** 2)
    a = (np.clip(d - .55, 0, 1) * strength * 255 * 1.6).clip(0, 200).astype(np.uint8)
    lay = np.zeros((H, W, 4), np.uint8); lay[..., 3] = a
    im.alpha_composite(Image.fromarray(lay, 'RGBA'))


def _margins(rng, n, ytop=0, ybot=H, avoid=(150, 930, 560, 1600)):
    """Points aléatoires évitant la zone de la carte centrale."""
    pts = []
    while len(pts) < n:
        x, y = rng.randint(20, W - 20), rng.randint(ytop, ybot)
        if avoid[0] < x < avoid[1] and avoid[2] < y < avoid[3]:
            continue
        pts.append((x, y))
    return pts


# ------------------------------------------------------------------ ARCADE NÉON
def arcade_A(seed):  # grille rétro + tubes néon
    rng = random.Random(seed); im = _grad([(0, (8, 4, 38)), (.6, (38, 8, 84)), (1, (96, 14, 112))])
    _glow(im, 540, 1600, 720, (255, 60, 200), .55); _glow(im, 540, 40, 600, (60, 140, 255), .35)
    ov, d = _ov(); hz = 1600
    for k in range(-16, 17):
        d.line([(540 + k * 38) * SS, hz * SS, (540 + k * 300) * SS, H * SS], fill=(255, 70, 210, 230), width=3 * SS // 2 + 1)
    for j in range(1, 12):
        y = hz + (j ** 1.9) * 7
        if y < H: d.line([0, y * SS, W * SS, y * SS], fill=(70, 225, 255, 230), width=3)
    for x in (34, W - 34):
        d.line([x * SS, 150 * SS, x * SS, 1500 * SS], fill=(70, 225, 255, 255) if x < 500 else (255, 70, 210, 255), width=9 * SS // 2)
    for (x, y) in _margins(rng, 38, 0, 600):
        r = rng.choice([3, 4, 6]); c = rng.choice([(255, 255, 255, 255), (120, 230, 255, 255), (255, 140, 230, 255)])
        if rng.random() < .35:
            d.line([(x - 12) * SS, y * SS, (x + 12) * SS, y * SS], fill=c, width=3); d.line([x * SS, (y - 12) * SS, x * SS, (y + 12) * SS], fill=c, width=3)
        else:
            d.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], fill=c)
    _put(im, ov, glow=9); _vignette(im, .45); return im


def arcade_B(seed):  # pixels colorés
    rng = random.Random(seed); im = _grad([(0, (6, 28, 60)), (.55, (30, 22, 96)), (1, (12, 56, 90))])
    ov, d = _ov(); cols = [(255, 214, 10), (60, 230, 160), (255, 90, 160), (90, 200, 255), (255, 140, 40)]
    for (x, y) in _margins(rng, 70, 0, H):
        s = rng.choice([16, 24, 32, 40, 56]); c = rng.choice(cols); a = rng.randint(120, 230)
        x, y = x // 8 * 8, y // 8 * 8
        d.rectangle([x * SS, y * SS, (x + s) * SS, (y + s) * SS], fill=c + (a,))
        if s >= 32: d.rectangle([(x + 6) * SS, (y + 6) * SS, (x + s - 14) * SS, (y + s - 14) * SS], fill=(255, 255, 255, 70))
    for i in range(0, W, 60):  # sol en damier
        for j, y in enumerate(range(1640, H, 60)):
            if (i // 60 + j) % 2 == 0: d.rectangle([i * SS, y * SS, (i + 60) * SS, (y + 60) * SS], fill=(255, 255, 255, 28))
    _put(im, ov, glow=0); _glow(im, 540, 1650, 700, (255, 90, 160), .25); _vignette(im, .4); return im


def arcade_C(seed):  # borne : cadre néon + lignes de balayage
    rng = random.Random(seed); im = _grad([(0, (4, 2, 24)), (.5, (24, 6, 64)), (1, (52, 6, 78))])
    ov, d = _ov()
    for k, (c, m) in enumerate([((70, 225, 255, 255), 26), ((255, 70, 210, 255), 52)]):
        d.rounded_rectangle([m * SS, m * SS, (W - m) * SS, (H - m) * SS], 70 * SS, outline=c, width=8 * SS // 2)
    d.rounded_rectangle([96 * SS, 96 * SS, (W - 96) * SS, (H - 96) * SS], 50 * SS, outline=(255, 214, 10, 150), width=3 * SS // 2)
    for (x, y) in [(110, 110), (W - 110, 110), (110, H - 110), (W - 110, H - 110)]:
        d.ellipse([(x - 16) * SS, (y - 16) * SS, (x + 16) * SS, (y + 16) * SS], fill=(255, 214, 10, 255))
    _put(im, ov, glow=10)
    lines = np.zeros((H, W, 4), np.uint8); lines[::6, :, 3] = 45; im.alpha_composite(Image.fromarray(lines, 'RGBA'))
    _glow(im, 540, 960, 900, (120, 60, 255), .25); _vignette(im, .7); return im


# ------------------------------------------------------------------ PLATEAU TÉLÉ
def show_A(seed):  # rideaux + projecteurs
    rng = random.Random(seed); im = _grad([(0, (46, 6, 30)), (.5, (86, 12, 50)), (1, (30, 6, 36))])
    ov, d = _ov()
    for x in range(-40, W + 40, 70):  # plis du rideau (haut et marges)
        sh = 40 + int(30 * math.sin(x / 70.0 * 1.7))
        d.polygon([(x * SS, 0), ((x + 70) * SS, 0), ((x + 70) * SS, 620 * SS), (x * SS, 620 * SS)], fill=(150 + sh, 24, 54 + sh // 2, 130))
    for x in (0, W - 150):  # rideaux latéraux
        for k in range(5):
            xx = x + k * 30; d.rectangle([xx * SS, 0, (xx + 30) * SS, H * SS], fill=(130 + k * 14, 18, 50, 95 if k % 2 else 60))
    _put(im, ov)
    beams = Image.new('RGBA', (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(beams)
    for (x0, x1, c) in [(120, 260, (255, 235, 170)), (960, 800, (255, 220, 190))]:
        bd.polygon([(x0 - 20, 0), (x0 + 20, 0), (x1 + 380, 1650), (x1 - 380, 1650)], fill=c + (60,))
    im.alpha_composite(beams.filter(ImageFilter.GaussianBlur(30)))
    _glow(im, 540, 1750, 640, (255, 190, 90), .55)  # sol de scène
    ov, d = _ov()
    for y in range(1650, H, 22):
        d.line([0, y * SS, W * SS, y * SS], fill=(0, 0, 0, 55), width=2)
    _put(im, ov); _vignette(im, .5); return im


def show_B(seed):  # marquee d'ampoules
    rng = random.Random(seed); im = _grad([(0, (8, 18, 66)), (.5, (20, 30, 110)), (1, (8, 14, 56))])
    _glow(im, 540, 960, 900, (70, 90, 255), .22)
    ov, d = _ov(); m = 40
    pts = []
    for x in range(m, W - m + 1, 58): pts += [(x, m), (x, H - m)]
    for y in range(m + 58, H - m, 58): pts += [(m, y), (W - m, y)]
    for i, (x, y) in enumerate(pts):
        on = (i + seed) % 2 == 0
        c = (255, 230, 120, 255) if on else (190, 150, 60, 255)
        d.ellipse([(x - 14) * SS, (y - 14) * SS, (x + 14) * SS, (y + 14) * SS], fill=c)
    d.rounded_rectangle([(m - 20) * SS, (m - 20) * SS, (W - m + 20) * SS, (H - m + 20) * SS], 40 * SS, outline=(255, 190, 70, 255), width=6 * SS // 2)
    for (x, y) in _margins(rng, 22, 90, H - 90, avoid=(100, 980, 520, 1620)):
        r = rng.choice([14, 20]); pts5 = []
        for k in range(10):
            a = math.pi / 5 * k - math.pi / 2; rr = r if k % 2 == 0 else r * .45; pts5.append(((x + rr * math.cos(a)) * SS, (y + rr * math.sin(a)) * SS))
        d.polygon(pts5, fill=(255, 235, 150, 200))
    _put(im, ov, glow=7); _vignette(im, .45); return im


def show_C(seed):  # pop : rayons + demi-teintes + confettis
    rng = random.Random(seed); im = _grad([(0, (74, 8, 92)), (.5, (110, 14, 120)), (1, (60, 8, 84))])
    ov, d = _ov(); cx, cy = 540, 900
    for k in range(36):
        a0 = k * math.tau / 36; a1 = a0 + math.tau / 72
        d.polygon([(cx * SS, cy * SS), ((cx + 2600 * math.cos(a0)) * SS, (cy + 2600 * math.sin(a0)) * SS), ((cx + 2600 * math.cos(a1)) * SS, (cy + 2600 * math.sin(a1)) * SS)], fill=(255, 80, 170, 70))
    for (gx, gy) in [(0, 0), (W, 0), (0, H), (W, H)]:  # demi-teintes dans les coins
        for i in range(0, 15):
            for j in range(0, 15):
                x = gx + (i * 26 if gx == 0 else -i * 26); y = gy + (j * 26 if gy == 0 else -j * 26); r = max(0, 11 - (i + j) * .45)
                if r > .8: d.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], fill=(255, 214, 60, 190))
    cols = [(255, 214, 10), (60, 230, 200), (255, 120, 80), (140, 200, 255)]
    for (x, y) in _margins(rng, 46, 0, H, avoid=(150, 930, 560, 1600)):
        w, h, a = rng.randint(10, 22), rng.randint(24, 44), rng.random() * math.tau; c = rng.choice(cols)
        pts = [(x + (px * math.cos(a) - py * math.sin(a)), y + (px * math.sin(a) + py * math.cos(a))) for px, py in [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]]
        d.polygon([(px * SS, py * SS) for px, py in pts], fill=c + (230,))
    _put(im, ov); _vignette(im, .35); return im


# ------------------------------------------------------------------ accessoires de Kess
def acc_arcade(d, cx, cy, s, mood):  # casque de joueur : écouteurs + micro
    z = lambda *a: [int(v * 2) for v in a]
    for sx in (-1, 1):
        x = cx + sx * 74 * s
        d.rounded_rectangle(z(x - 15 * s, cy - 12 * s, x + 15 * s, cy + 36 * s), int(12 * s * 2), fill=(70, 225, 255), outline=(30, 40, 90), width=int(4 * s * 2))
        d.rounded_rectangle(z(x - 8 * s, cy - 4 * s, x + 8 * s, cy + 28 * s), int(8 * s * 2), fill=(255, 70, 210))
    d.arc(z(cx - 74 * s, cy - 60 * s, cx + 74 * s, cy + 40 * s), 190, 350, fill=(30, 40, 90), width=int(9 * s * 2))
    d.arc(z(cx - 74 * s, cy - 60 * s, cx + 74 * s, cy + 40 * s), 190, 350, fill=(70, 225, 255), width=int(5 * s * 2))
    d.line(z(cx + 74 * s, cy + 36 * s, cx + 50 * s, cy + 60 * s, cx + 24 * s, cy + 58 * s), fill=(30, 40, 90), width=int(5 * s * 2), joint='curve')
    d.ellipse(z(cx + 16 * s, cy + 50 * s, cx + 32 * s, cy + 66 * s), fill=(255, 70, 210))


def acc_show(d, cx, cy, s, mood):  # nœud papillon + petite étoile
    z = lambda *a: [int(v * 2) for v in a]
    y = cy + 68 * s; c = (230, 40, 70); o = (110, 10, 40)
    d.polygon(z(cx - 4 * s, y, cx - 44 * s, y - 24 * s, cx - 44 * s, y + 24 * s), fill=c, outline=o)
    d.polygon(z(cx + 4 * s, y, cx + 44 * s, y - 24 * s, cx + 44 * s, y + 24 * s), fill=c, outline=o)
    d.rounded_rectangle(z(cx - 12 * s, y - 14 * s, cx + 12 * s, y + 14 * s), int(6 * s * 2), fill=(255, 90, 110), outline=o)
    sx, sy, r = cx + 56 * s, cy - 150 * s, 16 * s
    pts = []
    for k in range(10):
        a = math.pi / 5 * k - math.pi / 2; rr = r if k % 2 == 0 else r * .45; pts.append((sx + rr * math.cos(a), sy + rr * math.sin(a)))
    d.polygon([(px * 2, py * 2) for px, py in pts], fill=(255, 220, 60), outline=(150, 100, 0))


# ------------------------------------------------------------------ catalogue
CARD = {  # palette des cartes (ombre, plaques sous la carte, fond de la barre de progression)
    'arcade': dict(CARD_SH=(10, 40, 120), CARD_P1=(255, 70, 210), CARD_P2=(70, 225, 255), BAR_BG=(18, 8, 56)),
    'show': dict(CARD_SH=(60, 6, 20), CARD_P1=(255, 170, 40), CARD_P2=(255, 220, 110), BAR_BG=(50, 8, 30)),
}
UNIVERSES = {
    'arcade': dict(label='Arcade néon', series='Kess Arcade', variants={'A': arcade_A, 'B': arcade_B, 'C': arcade_C}, acc=acc_arcade),
    'show': dict(label='Plateau télé', series='Kess Show', variants={'A': show_A, 'B': show_B, 'C': show_C}, acc=acc_show),
}


from universes2 import UNIVERSES2, CARD2
UNIVERSES.update(UNIVERSES2); CARD.update(CARD2)
CHOSEN = {'arcade': 'A', 'show': 'B', 'ecole': 'B', 'espace': 'A', 'safari': 'C', 'globe': 'B', 'enquete': 'B', 'flash': 'C'}  # variantes validées par Mathieu le 01/12

LIGHT = {('ecole', 'B'), ('ecole', 'C'), ('safari', 'A'), ('safari', 'C'), ('globe', 'A'), ('globe', 'B'), ('globe', 'C')}  # fonds clairs : bandeau sombre derrière l'en-tête (texte blanc)

def _with_band(fn):
    def f(seed):
        im = fn(seed)
        band = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(band)
        d.rounded_rectangle([96, 262, 984, 520], 44, fill=(12, 16, 40, 150))
        im.alpha_composite(band.filter(ImageFilter.GaussianBlur(4)))
        return im
    return f

def get(name, variant=None):
    variant = variant or CHOSEN[name]
    u = UNIVERSES[name]
    bg = _with_band(u['variants'][variant]) if (name, variant) in LIGHT else u['variants'][variant]
    return dict(name=name, variant=variant, label=u['label'], series=u['series'], bg=bg, acc=u['acc'], card=CARD[name])
