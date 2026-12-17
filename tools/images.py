"""Prépare les images du site (WebP 480/960/1600 + tailles) et le logo.
Usage : python3 tools/images.py
Sources : photos et logos du WordPress actuel (batinova-renov.fr/wp-content/uploads), copiés dans sources/.
"""
import os, json
from PIL import Image, ImageOps

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SRC = os.path.join(ROOT, 'sources')
OUT = os.path.join(ROOT, 'assets', 'img')
os.makedirs(OUT, exist_ok=True)
WIDTHS = [480, 960, 1600]

# nom final : fichier source (photos réelles des chantiers BATINOVA)
PHOTOS = {
    'habillage-decor-alpin': 'habillage-bois-decor-alpin.webp',
    'habillage-fenetre':     'habillage-bois-fenetre.webp',
    'chevet-bois':           'chevet-bois-prise.webp',
    'piece-de-vie':          'piece-de-vie-lumiere.webp',
    'plan-bois-montagne':    'plan-bois-decor-montagne.webp',
    'porte-bois':            'porte-interieure-bois.webp',
    'verriere':              'verriere-interieure-noire.webp',
}

sizes = {}
for name, f in PHOTOS.items():
    im = ImageOps.exif_transpose(Image.open(os.path.join(SRC, f))).convert('RGB')
    sizes[name] = list(im.size)
    for w in WIDTHS:
        if w > im.size[0] and w != WIDTHS[0]:
            continue
        r = min(1, w / im.size[0])
        x = im.resize((round(im.size[0] * r), round(im.size[1] * r)), Image.LANCZOS)
        x.save(os.path.join(OUT, f'{name}-{w}.webp'), 'WEBP', quality=78, method=6)
# Plan de travail en L (bas de la photo plan-bois-decor-montagne) : sujet de la page cuisine
im = Image.open(os.path.join(SRC, PHOTOS['plan-bois-montagne'])).convert('RGB')
im = im.crop((0, int(im.size[1] * .58), im.size[0], int(im.size[1] * .985)))
sizes['plan-travail'] = list(im.size)
for w in WIDTHS:
    r = min(1, w / im.size[0])
    im.resize((round(im.size[0] * r), round(im.size[1] * r)), Image.LANCZOS).save(os.path.join(OUT, f'plan-travail-{w}.webp'), 'WEBP', quality=78, method=6)
# Version hero (plus haute, pleine résolution) : fresque en haut, plan de travail sur la moitié basse
im = Image.open(os.path.join(SRC, PHOTOS['plan-bois-montagne'])).convert('RGB')
im = im.crop((0, int(im.size[1] * .40), im.size[0], int(im.size[1] * .985)))
sizes['plan-hero'] = list(im.size)
for w in WIDTHS:
    r = min(1, w / im.size[0])
    im.resize((round(im.size[0] * r), round(im.size[1] * r)), Image.LANCZOS).save(os.path.join(OUT, f'plan-hero-{w}.webp'), 'WEBP', quality=80, method=6)
# Triptyque menuiserie intérieure (verrière, porte, chevet) pour les grands formats paysage
H = 1000; GAP = 10
parts = []
for f, fy in (('verriere-interieure-noire.webp', .18), ('porte-interieure-bois.webp', .5), ('chevet-bois-prise.webp', .62)):
    p_ = Image.open(os.path.join(SRC, f)).convert('RGB')
    r = 760 / p_.size[0]; p_ = p_.resize((760, round(p_.size[1] * r)), Image.LANCZOS)
    top = int((p_.size[1] - H) * fy); parts.append(p_.crop((0, top, 760, top + H)))
tri = Image.new('RGB', (760 * 3 + GAP * 2, H), (18, 17, 16))
for k, p_ in enumerate(parts): tri.paste(p_, (k * (760 + GAP), 0))
sizes['interieur-triptyque'] = list(tri.size)
for w in WIDTHS:
    r = min(1, w / tri.size[0])
    tri.resize((round(tri.size[0] * r), round(tri.size[1] * r)), Image.LANCZOS).save(os.path.join(OUT, f'interieur-triptyque-{w}.webp'), 'WEBP', quality=80, method=6)
# Gros plan des lames de bois verticales (mur sous la fenêtre) : visuel du bardage en attendant une photo de façade
im = Image.open(os.path.join(SRC, PHOTOS['habillage-fenetre'])).convert('RGB')
W_, H_ = im.size
im = im.crop((int(W_ * .30), int(H_ * .43), int(W_ * .75), int(H_ * .625)))
sizes['lames-bois'] = list(im.size)
for w in (480, 960):
    r = min(1, w / im.size[0])
    im.resize((round(im.size[0] * r), round(im.size[1] * r)), Image.LANCZOS).save(os.path.join(OUT, f'lames-bois-{w}.webp'), 'WEBP', quality=82, method=6)
json.dump(sizes, open(os.path.join(OUT, 'sizes.json'), 'w'), indent=1)

# Logo : le « B » doré seul (colonnes 155-463 du logo horizontal transparent)
logo = Image.open(os.path.join(SRC, 'LOGO-SITE-BATINOVA.png')).convert('RGBA')
mark = logo.crop((150, 0, 470, logo.size[1]))
mark = mark.crop(mark.split()[3].getbbox())
for h in (96, 192):
    r = h / mark.size[1]
    mark.resize((round(mark.size[0] * r), h), Image.LANCZOS).save(os.path.join(OUT, f'logo-b-{h}.png'), optimize=True)
full = logo.crop(logo.split()[3].getbbox())
r = 600 / full.size[0]
full.resize((600, round(full.size[1] * r)), Image.LANCZOS).save(os.path.join(OUT, 'logo-batinova.png'), optimize=True)

# Icônes : B doré sur fond anthracite
def icon(px):
    bg = Image.new('RGBA', (px, px), (23, 22, 20, 255))
    m = mark.copy(); r = px * 0.72 / mark.size[1]
    m = m.resize((round(mark.size[0] * r), round(mark.size[1] * r)), Image.LANCZOS)
    bg.alpha_composite(m, ((px - m.size[0]) // 2, (px - m.size[1]) // 2))
    return bg
icon(192).save(os.path.join(OUT, 'icon-192.png'))
icon(180).save(os.path.join(OUT, 'icon-180.png'))
icon(48).save(os.path.join(ROOT, 'favicon.ico'), sizes=[(48, 48), (32, 32), (16, 16)])

# Image de partage (1200x630)
og = Image.open(os.path.join(SRC, PHOTOS['habillage-decor-alpin'])).convert('RGB')
og = ImageOps.fit(og, (1200, 630), Image.LANCZOS)
og.save(os.path.join(OUT, 'og-batinova.jpg'), quality=82)
print('ok', len(PHOTOS), 'photos')
