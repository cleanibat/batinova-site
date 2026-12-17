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
