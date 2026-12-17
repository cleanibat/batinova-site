"""Carte de la zone d'intervention BATINOVA : carte plate de la Maurienne, zone surlignée.
Usage : python3 tools/carte.py   (Pillow seulement)
Entrées : sources/maurienne-communes.json (contours des 53 communes des 5 intercommunalités de Maurienne, geo.api.gouv.fr)
          sources/osm-maurienne.json (Arc et routes, © OpenStreetMap)
Sorties : assets/img/carte-zone-{800,1400,2000}.webp + assets/img/carte.json (positions des lieux en %, lu par build.py)
"""
import os, math, json
from PIL import Image, ImageDraw, ImageFilter, ImageChops

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
LON0, LON1, LAT0, LAT1 = 6.06, 7.24, 45.03, 45.625
Z = 11; SS = 3   # zoom 11 : la carte fait ~1 800 px de large, traits lisibles une fois affichée

def merc(lat, lon):
    n = 2 ** Z * 256
    s = math.sin(math.radians(lat))
    return (lon + 180) / 360 * n, (0.5 - math.log((1 + s) / (1 - s)) / (4 * math.pi)) * n
X0, Y0 = merc(LAT1, LON0); X1, Y1 = merc(LAT0, LON1)
W, H = int(X1 - X0), int(Y1 - Y0)
def P(lat, lon):
    x, y = merc(lat, lon); return ((x - X0) * SS, (y - Y0) * SS)

BG = (243, 238, 229)
img = Image.new('RGB', (W * SS, H * SS), BG)

# ---- masque de la zone (union des communes)
mask = Image.new('L', img.size, 0); dm = ImageDraw.Draw(mask)
def rings(g):
    if g['type'] == 'Polygon': return [g['coordinates'][0]]
    return [p[0] for p in g['coordinates']]
for c in json.load(open(os.path.join(ROOT, 'sources/maurienne-communes.json'))):
    for ring in rings(c['geom']):
        dm.polygon([P(lat, lon) for lon, lat in ring], fill=255)
mask = mask.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3))   # bouche les interstices entre communes

# ---- aplat doré de la zone
zone = Image.new('RGB', img.size, (234, 218, 182))
img = Image.composite(zone, img, mask)

# ---- Arc et routes
geo = json.load(open(os.path.join(ROOT, 'sources/osm-maurienne.json')))
d = ImageDraw.Draw(img)
def draw(kind, width, fill):
    for line in geo[kind]:
        p = [P(lat, lon) for lat, lon in line]
        if len(p) > 1: d.line(p, fill=fill, width=round(width * SS), joint='curve')
draw('secondary', 2, (196, 184, 162))
draw('river', 4, (96, 146, 178))
for k in ('trunk', 'primary'): draw(k, 5.5, (176, 164, 144))
for k in ('trunk', 'primary'): draw(k, 3.2, (255, 255, 255))
draw('motorway', 8, (150, 104, 30)); draw('motorway', 5, (232, 170, 70))

# ---- hors zone : voile clair pour que la zone ressorte
veil = Image.new('RGB', img.size, BG)
outside = ImageChops.invert(mask).point(lambda v: int(v * .62))
img = Image.composite(veil, img, outside)

# ---- contour de la zone
edge = ImageChops.subtract(mask.filter(ImageFilter.MaxFilter(11)), mask)
img = Image.composite(Image.new('RGB', img.size, (166, 124, 42)), img, edge)

img = img.resize((W, H), Image.LANCZOS)
for w in (800, 1400, 2000):
    img.resize((w, round(H * w / W)), Image.LANCZOS).save(os.path.join(ROOT, f'assets/img/carte-zone-{w}.webp'), 'WEBP', quality=84, method=6)

# ---- lieux (étiquettes posées en HTML par build.py) : nom, lat, lon, type, côté de l'étiquette, visible sur mobile
PLACES = [
    ('Saint-Jean-de-Maurienne', 45.2775, 6.3452, 'hub', 'r', 1),
    ('Aiguebelle', 45.5424, 6.3064, 'ville', 'r', 1),
    ('La Chambre', 45.3589, 6.2999, 'ville', 'l', 0),
    ('Saint-Michel-de-Maurienne', 45.2179, 6.4751, 'ville', 't', 0),
    ('Modane', 45.2015, 6.6728, 'ville', 'b', 1),
    ('Val-Cenis', 45.2853, 6.8766, 'ville', 't', 1),
    ('Bonneval-sur-Arc', 45.3713, 7.0476, 'ville', 't', 0),
    ('Saint-François-Longchamp', 45.4079, 6.3468, 'station', 'r', 0),
    ('La Toussuire', 45.2558, 6.2627, 'station', 'l', 0),
    ('Le Corbier', 45.2402, 6.2682, 'station', '', 0),
    ('Les Bottières', 45.2657, 6.2964, 'station', '', 0),
    ('Saint-Sorlin-d’Arves', 45.2214, 6.2290, 'station', 'b', 0),
    ('Saint-Jean-d’Arves', 45.2062, 6.2731, 'station', '', 0),
    ('Albiez-Montrond', 45.2050, 6.3330, 'station', '', 0),
    ('Les Karellis', 45.2286, 6.4065, 'station', '', 0),
    ('Valloire', 45.1650, 6.4296, 'station', 'l', 0),
    ('Valmeinier', 45.1853, 6.4808, 'station', '', 0),
    ('Aussois', 45.2275, 6.7414, 'station', 'b', 0),
]
def pct(lat, lon):
    x, y = merc(lat, lon); return round((x - X0) / W * 100, 2), round((y - Y0) / H * 100, 2)
out = {'ratio': round(W / H, 4), 'places': [], 'labels': [
    {'text': 'Vers Chambéry · Albertville', 'pos': pct(45.598, 6.075), 'cls': 'edge'},
    {'text': 'ITALIE', 'pos': pct(45.16, 7.12), 'cls': 'country'},
    {'text': 'Maurienne', 'pos': pct(45.335, 6.60), 'cls': 'region'}]}
for n, lat, lon, kind, side, mob in PLACES:
    x, y = pct(lat, lon)
    out['places'].append({'name': n, 'kind': kind, 'side': side, 'mobile': mob, 'x': x, 'y': y})
json.dump(out, open(os.path.join(ROOT, 'assets/img/carte.json'), 'w'), ensure_ascii=False, indent=1)
print('carte', W, 'x', H)
