#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Générateur du site BATINOVA (batinova-renov.fr), sans WordPress.

  python3 build.py              -> dist/  (production, indexable, formulaire contact.php)
  python3 build.py --preview    -> docs/  (aperçu GitHub Pages /batinova-site/, noindex, envoi simulé)

Deux familles de pages :
  - pages SEO (menu, contenu plus complet) aux adresses du WordPress quand elles existent ;
  - landing pages Google Ads /devis/<service>/ (sans menu, formulaire dans le hero, noindex).
"""
import os, sys, json, shutil, html, datetime, hashlib, math
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, 'src'))
from data import *  # noqa

PREVIEW = '--preview' in sys.argv
BASE = '/batinova-site/' if PREVIEW else '/'
OUT = os.path.join(ROOT, 'docs' if PREVIEW else 'dist')
TODAY = datetime.date.today().isoformat()
SIZES = json.load(open(os.path.join(ROOT, 'assets/img/sizes.json')))
VER = hashlib.md5((open(os.path.join(ROOT, 'src/site.css')).read() + open(os.path.join(ROOT, 'src/site.js')).read()).encode()).hexdigest()[:8]
E = html.escape
SITEMAP = []

def u(p=''): return BASE + p.lstrip('/')
def absu(p=''): return DOMAIN + '/' + p.lstrip('/')

# ------------------------------------------------------------------ icônes
def _s(d, fill=False):
    a = 'fill="currentColor"' if fill else 'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
    return f'<svg viewBox="0 0 24 24" {a} aria-hidden="true">{d}</svg>'
I = {
 'check': _s('<path d="M20 6L9 17l-5-5"/>'),
 'phone': _s('<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>'),
 'wa': _s('<path d="M12 2a10 10 0 0 0-8.6 15l-1.4 5 5.1-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3z"/>', True),
 'arrow': _s('<path d="M5 12h14M13 6l6 6-6 6"/>'),
 'pin': _s('<path d="M12 22s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>'),
 'mail': _s('<rect x="2" y="4" width="20" height="16" rx="2"/><path d="M22 6l-10 7L2 6"/>'),
 'chev': _s('<path d="M6 9l6 6 6-6"/>'),
 'user': _s('<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>'),
 'ruler': _s('<path d="M3 17L17 3l4 4L7 21z"/><path d="M7 13l2 2M10 10l2 2M13 7l2 2"/>'),
 'doc': _s('<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M9 13h6M9 17h4"/>'),
 'home': _s('<path d="M3 10.5L12 3l9 7.5V21H3z"/><path d="M9 21v-7h6v7"/>'),
 'mount': _s('<path d="M2 20l7-12 4 6 3-4 6 10z"/><path d="M7.5 10.5l1.5 1.5 1.5-1.5"/>'),
 'window': _s('<rect x="4" y="3" width="16" height="18" rx="1"/><path d="M12 3v18M4 12h16"/>'),
 'door': _s('<path d="M5 21V4a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v17M3 21h18"/><circle cx="15" cy="12" r="1"/>'),
 'layers': _s('<path d="M12 2l10 5-10 5L2 7z"/><path d="M2 12l10 5 10-5M2 17l10 5 10-5"/>'),
 'grid': _s('<rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/>'),
 'tool': _s('<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.4-.6-.6-2.4z"/>'),
 'sun': _s('<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>'),
 'menu': _s('<path d="M3 6h18M3 12h18M3 18h18"/>'),
 'euro': _s('<path d="M18 7a7 7 0 1 0 0 10M4 10h10M4 14h10"/>'),
 'camera': _s('<path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4"/>'),
}
ITEM_ICONS = {
 'renovation': ['layers', 'grid', 'sun', 'phone'],
 'interieur': ['grid', 'door', 'window', 'ruler'],
 'exterieur': ['window', 'door', 'layers', 'tool'],
 'bardage': ['home', 'layers', 'ruler', 'mount'],
 'habillage': ['layers', 'home', 'ruler', 'mount'],
 'cuisine': ['ruler', 'layers', 'grid', 'tool'],
}

# ------------------------------------------------------------------ images
def srcset(name):
    return ', '.join(f"{u(f'assets/img/{name}-{w}.webp')} {w}w" for w in (480, 960, 1600)
                     if os.path.exists(os.path.join(ROOT, f'assets/img/{name}-{w}.webp')))

def img(name, alt='', sizes='(max-width: 760px) 100vw, 50vw', eager=False):
    w, h = SIZES[name]
    attrs = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    fx, fy = FOCUS.get(name, (50, 50))
    if (fx, fy) != (50, 50): attrs += f' style="object-position:{fx}% {fy}%"'
    return f'<img src="{u(f"assets/img/{name}-960.webp")}" srcset="{srcset(name)}" sizes="{sizes}" width="{w}" height="{h}" alt="{E(alt)}" {attrs}>'

# ------------------------------------------------------------------ tête
def head(title, desc, path, image='og-batinova.jpg', schema=None, index=True, preload=None):
    canon = absu(path)
    robots = 'noindex, nofollow' if PREVIEW else ('index, follow, max-image-preview:large' if index else 'noindex, follow')
    if GTM_ID and not PREVIEW:
        gtm = f"""<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{GTM_ID}');</script>"""
    else:
        gtm = '<!-- Google Tag Manager : renseigner GTM_ID dans src/data.py -->'
    ld = ''.join('<script type="application/ld+json">' + json.dumps(s, ensure_ascii=False, separators=(',', ':')) + '</script>\n' for s in (schema or []))
    pre = ''
    if preload:
        pre = f'<link rel="preload" as="image" href="{u(f"assets/img/{preload}-960.webp")}" imagesrcset="{srcset(preload)}" imagesizes="100vw" fetchpriority="high">\n'
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#171614">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{absu('assets/img/' + image)}">
<link rel="icon" href="{u('favicon.ico')}" sizes="48x48">
<link rel="icon" href="{u('assets/img/icon-192.png')}" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="{u('assets/img/icon-180.png')}">
<link rel="preload" href="{u('assets/fonts/intertight.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{u('assets/fonts/inter.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{u('assets/fonts/instrument-italic.woff2')}" as="font" type="font/woff2" crossorigin>
{pre}<link rel="stylesheet" href="{u('assets/css/site.css')}?v={VER}">
<script src="{u('assets/js/site.js')}?v={VER}" defer></script>
{gtm}
{ld}</head>
"""

def org_schema():
    return {
        "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "@id": DOMAIN + "/#entreprise",
        "name": BRAND, "legalName": "BATINOVA SAS", "url": DOMAIN + "/", "telephone": PHONE_INTL, "email": EMAIL,
        "logo": absu('assets/img/logo-batinova.png'), "image": absu('assets/img/og-batinova.jpg'),
        "description": "Rénovation clé en main, menuiserie intérieure et extérieure, bardage et habillage bois, cuisines sur mesure en Maurienne (Savoie).",
        "areaServed": [{"@type": "Place", "name": t + ", Savoie"} for t in ZONE_ALL] + [{"@type": "Place", "name": "Vallée de la Maurienne"}],
        "taxID": "94428911500015",
        "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s['name'], "url": absu(s['slug'])}} for s in SERVICES],
    }

def faq_schema(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def crumb_schema(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": absu(p)} for i, (n, p) in enumerate(items)]}

# ------------------------------------------------------------------ en-tête / pied
def brand_html():
    return (f'<a class="brand" href="{u()}" aria-label="{BRAND}, accueil"><img src="{u("assets/img/logo-b-96.png")}" width="54" height="96" alt="">'
            f'<span><b>{BRAND}</b><small>Entreprise générale du bâtiment</small></span></a>')

NAV = [('Rénovation', 'renovation-cle-en-main/'), ('Menuiserie intérieure', 'menuiserie-interieure/'),
       ('Menuiserie extérieure', 'menuiserie-exterieure/'), ('Bardage', 'bardage-exterieur/'), ('Habillage bois', 'habillage-bois-interieur/'),
       ('Cuisines', 'cuisine-sur-mesure/'), ('Réalisations', 'nos-realisations/')]

def header(current='', lp=False):
    tel = f'<a class="hdr-tel" href="tel:{PHONE_INTL}" aria-label="Appeler le {PHONE}">{I["phone"]}<span>{PHONE}</span></a>'
    if lp:
        return f"""<body class="lp"><a class="skip" href="#devis">Aller au formulaire</a>
<header class="hdr"><div class="hdr-in">{brand_html()}<div class="hdr-cta">{tel}<a class="btn btn-gold btn-sm" href="#devis">Devis gratuit</a></div></div></header>
<main>"""
    cur = ' aria-current="page"'
    nav = ''.join(f'<a href="{u(p)}"{cur if p == current else ""}>{n}</a>' for n, p in NAV)
    mnav = ''.join(f'<a href="{u(p)}"><span>0{k + 1}</span>{n}</a>' for k, (n, p) in enumerate(NAV))
    return f"""<body><a class="skip" href="#contenu">Aller au contenu</a>
<header class="hdr"><div class="hdr-in">{brand_html()}<nav class="nav" aria-label="Menu principal">{nav}</nav>
<div class="hdr-cta">{tel}<a class="btn btn-gold btn-sm" href="{u('contact/')}">Devis gratuit</a></div>
<button class="burger" type="button" aria-label="Ouvrir le menu" aria-expanded="false" aria-controls="mnav"><i></i><i></i></button></div></header>
<nav class="mnav" id="mnav" aria-label="Menu mobile">{mnav}<a class="btn btn-gold btn-block" href="{u('contact/')}">Demander un devis gratuit {I['arrow']}</a>
<p class="mnav-tel"><a href="{u(PRO_SLUG)}">Architectes et pros</a> · <a href="tel:{PHONE_INTL}">{PHONE}</a> · <a href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp</a></p></nav>
<main id="contenu">"""

def mbar(lp=False):
    devis = '#devis' if lp else u('contact/')
    return (f'<nav class="mbar" aria-label="Actions rapides"><a class="m-tel" href="tel:{PHONE_INTL}">{I["phone"]}Appeler</a>'
            f'<a class="m-wa" href="{WHATSAPP}" target="_blank" rel="noopener">{I["wa"]}WhatsApp</a>'
            f'<a class="m-devis" href="{devis}">Devis gratuit</a></nav>')

def footer(lp=False):
    year = datetime.date.today().year
    if lp:
        return f"""</main>
<footer class="ftr ftr-lp"><div class="wrap"><div class="ftr-bottom">
<span>© {year} {BRAND} · {TAGLINE}</span>
<span><a href="{u()}">Site BATINOVA</a> · <a href="{u('mentions-legales/')}">Mentions légales</a> · <a href="{u('confidentialite/')}">Confidentialité</a></span></div></div></footer>
{mbar(True)}
</body></html>"""
    svc = ''.join(f'<li><a href="{u(s["slug"])}">{E(s["name"])}</a></li>' for s in SERVICES)
    towns = ''.join(f'<li>{E(t)}</li>' for t in ZONE_ALL[:6])
    return f"""</main>
<footer class="ftr"><div class="wrap">
<div class="ftr-top"><h2>Un projet en Maurienne ? <em>Parlons-en.</em></h2><div class="btns"><a class="btn btn-gold" href="{u('contact/')}">Demander un devis {I['arrow']}</a><a class="btn btn-line" href="tel:{PHONE_INTL}">{PHONE}</a></div></div>
<div class="ftr-grid">
<div>{brand_html()}<p>Rénovation clé en main, menuiserie et agencement sur mesure, en station comme en vallée.</p></div>
<div><h4>Services</h4><ul>{svc}</ul></div>
<div><h4>Maurienne</h4><ul>{towns}</ul></div>
<div><h4>Contact</h4><ul><li><a href="tel:{PHONE_INTL}">{PHONE}</a></li><li><a href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{u('nos-realisations/')}">Réalisations</a></li><li><a href="{u(PRO_SLUG)}">Architectes et pros</a></li></ul></div>
</div>
<p class="wordmark" aria-hidden="true">BATINOVA</p>
<div class="ftr-bottom"><span>© {year} {BRAND} · Entreprise générale du bâtiment</span><span><a href="{u('mentions-legales/')}">Mentions légales</a> · <a href="{u('confidentialite/')}">Confidentialité</a></span></div></div></footer>
{mbar()}
</body></html>"""

def write(path, content, sitemap=True):
    dest = os.path.join(OUT, path, 'index.html') if path else os.path.join(OUT, 'index.html')
    if path.endswith('.html'): dest = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, 'w').write(content)
    if sitemap: SITEMAP.append(path)

# ------------------------------------------------------------------ blocs
def eyebrow(t): return f'<span class="eyebrow">{E(t)}</span>'

def reas_list(items=REASSURANCE):
    return '<ul class="reas">' + ''.join(f'<li>{I["check"]}{E(r)}</li>' for r in items) + '</ul>'

def band():
    words = [s['name'] for s in SERVICES] + ['La Toussuire', 'Le Corbier', 'Saint-Sorlin-d’Arves', 'Valloire', 'Saint-Jean-de-Maurienne', 'Modane']
    row = ''.join(f'<span>{E(w)}</span><b aria-hidden="true">✦</b>' for w in words)
    return f'<div class="marquee" aria-hidden="true"><div class="marquee-track">{row}{row}</div></div>'

def intro(eb, h2, p='', center=False):
    return (f'<div class="sec-head{" center" if center else ""} rv"><div>{eyebrow(eb)}<h2>{h2}</h2></div>'
            + (f'<p>{p}</p>' if p else '') + '</div>')

def service_cards(exclude=None):
    out = ''; n = 0
    for s in SERVICES:
        if s['k'] == exclude: continue
        n += 1
        out += (f'<a class="card rv" href="{u(s["slug"])}"><div class="card-img">{img(s["photo"], s["alt"], "(max-width:640px) 100vw, 50vw")}</div>'
                f'<div class="card-ov"><span class="card-n">0{n}</span><h3>{E(s["name"])}</h3><p>{E(s["card"])}</p></div><span class="card-arr">{I["arrow"]}</span></a>')
    return f'<div class="cards{" cards-rest" if exclude else ""}">{out}</div>'

def tiles(items, icons=None, cls=''):
    return f'<div class="feats {cls}">' + ''.join(
        f'<div class="feat rv"><span class="feat-n">0{k + 1}</span><h3>{E(t)}</h3><p>{E(p)}</p></div>' for k, (t, p) in enumerate(items)) + '</div>'

def atouts_tiles():
    return tiles([(t, p) for _, t, p in ATOUTS])

def steps():
    return '<div class="steps">' + ''.join(f'<div class="step rv"><span class="step-n">0{k + 1}</span><h3>{E(t)}</h3><p>{E(p)}</p></div>' for k, (t, p) in enumerate(ETAPES)) + '</div>'

LAYOUT = ['w2 h2', 'h2', 'h2', 'w2 h2', 'h2', '', '']
def gallery(names=None, layout=None):
    items = [r for r in REALISATIONS if names is None or r[0] in names]
    if names: items.sort(key=lambda r: names.index(r[0]))
    lay = layout or LAYOUT
    out = ''
    for k, (n, t, d) in enumerate(items):
        out += f'<figure class="{lay[k % len(lay)]} rv">{img(n, t, "(max-width:640px) 85vw, 50vw")}<figcaption>{E(t)}<span>{E(d)}</span></figcaption></figure>'
    return f'<div class="gallery">{out}</div>'

def faq(items):
    return '<div class="faq">' + ''.join(f'<details class="rv"><summary>{E(q)}<i aria-hidden="true"></i></summary><p>{E(a)}</p></details>' for q, a in items) + '</div>'

def faq_section(eb, h2, items, cta='#devis'):
    return f"""<section class="sec"><div class="wrap faq-grid"><div class="faq-side rv">{eyebrow(eb)}<h2>{h2}</h2>
<p>Une autre question ? Appelez-nous ou écrivez-nous sur WhatsApp.</p><div class="btns"><a class="btn btn-dark" href="{cta}">Demander un devis {I['arrow']}</a><a class="btn btn-ghost" href="tel:{PHONE_INTL}">{PHONE}</a></div></div>
{faq(items)}</div></section>"""

CARTE = json.load(open(os.path.join(ROOT, 'assets/img/carte.json')))

def carte():
    pins = ''
    for p in CARTE['places']:
        lab = f'<b class="lab {p["side"]}{"" if p["mobile"] else " dk"}">{E(p["name"])}</b>' if p['side'] else ''
        pins += f'<span class="pin {p["kind"]}" style="left:{p["x"]}%;top:{p["y"]}%" title="{E(p["name"])}"><i></i>{lab}</span>'
    labels = ''.join(f'<span class="mlabel {l["cls"]}" style="left:{l["pos"][0]}%;top:{l["pos"][1]}%">{E(l["text"])}</span>' for l in CARTE['labels'])
    srcs = ', '.join(f"{u(f'assets/img/carte-zone-{w}.webp')} {w}w" for w in (800, 1400, 2000))
    return (f'<figure class="carte" style="aspect-ratio:{CARTE["ratio"]}"><img src="{u("assets/img/carte-zone-1400.webp")}" srcset="{srcs}" '
            f'sizes="(max-width:980px) 100vw, 640px" alt="Carte de la zone d’intervention de BATINOVA : toute la vallée de la Maurienne, en Savoie" loading="lazy" decoding="async">'
            f'{labels}{pins}</figure>'
            '<p class="carte-leg"><span><i class="lg-zone"></i>Zone d’intervention</span><span><i class="lg-ville"></i>Ville</span><span><i class="lg-station"></i>Station</span>'
            '<span class="osm">Fond © OpenStreetMap</span></p>')

def zone_section(cta_href=None):
    cta = cta_href or u('contact/')
    names = ['Saint-Jean-de-Maurienne', 'La Chambre', 'Saint-Michel-de-Maurienne', 'Modane'] + ZONE_STATIONS
    towns = ''.join(f'<li>{E(t)}</li>' for t in dict.fromkeys(names))
    return f"""<section class="sec sec-cream"><div class="wrap zone">
<div class="rv">{eyebrow('Zone d’intervention')}<h2>Toute la Maurienne, <em>en station comme en vallée</em></h2>
<p>D’Aiguebelle à Bonneval-sur-Arc, nous intervenons dans toutes les communes de la vallée et dans ses stations, pour les résidences principales comme secondaires.</p>
<ul class="towns">{towns}</ul>
<a class="btn btn-dark" href="{cta}">Vérifier pour ma commune {I['arrow']}</a></div>
<div class="zone-map rv">{carte()}</div></div></section>"""

def cta_band(lp=False):
    devis = '#devis' if lp else u('contact/')
    return f"""<section class="sec sec-tight"><div class="wrap"><div class="cta-band rv"><div class="cta-bg">{img('habillage-fenetre', '', '100vw')}</div>
<div class="cta-in">{eyebrow('Devis gratuit')}<h2>Un projet en Maurienne ? <em>Parlons-en.</em></h2><p>Décrivez-le en une minute, ou appelez-nous directement.</p>
<div class="btns"><a class="btn btn-gold" href="{devis}">Demander mon devis {I['arrow']}</a><a class="btn btn-line" href="tel:{PHONE_INTL}">{PHONE}</a></div></div></div></div></section>"""

STAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.8l2.8 5.9 6.4.8-4.7 4.4 1.2 6.4L12 17.2l-5.7 3.1 1.2-6.4-4.7-4.4 6.4-.8z"/></svg>'
G_LOGO = ('<svg class="g-logo" viewBox="0 0 48 48" aria-hidden="true"><path fill="#4285F4" d="M45.1 24.5c0-1.6-.1-3.1-.4-4.5H24v8.5h11.8c-.5 2.8-2.1 5.1-4.4 6.7v5.5h7.1c4.2-3.8 6.6-9.5 6.6-16.2z"/>'
          '<path fill="#34A853" d="M24 46c5.9 0 10.9-2 14.5-5.3l-7.1-5.5c-2 1.3-4.5 2.1-7.4 2.1-5.7 0-10.6-3.8-12.3-9H4.4v5.7C8 41.1 15.4 46 24 46z"/>'
          '<path fill="#FBBC05" d="M11.7 28.3c-.4-1.3-.7-2.8-.7-4.3s.3-3 .7-4.3V14H4.4C2.9 17 2 20.4 2 24s.9 7 2.4 10z"/>'
          '<path fill="#EA4335" d="M24 10.8c3.2 0 6.1 1.1 8.4 3.3l6.3-6.3C34.9 4.2 29.9 2 24 2 15.4 2 8 6.9 4.4 14l7.3 5.7c1.7-5.2 6.6-8.9 12.3-8.9z"/></svg>')

def stars(n=5):
    return f'<span class="stars" role="img" aria-label="{n} étoiles sur 5">' + ''.join(STAR if k < n else STAR.replace('<svg', '<svg class="off"') for k in range(5)) + '</span>'

def avis_section(cls='sec-cream', items=None):
    cards = ''.join(f'<figure class="avis-card rv">{stars(n)}<blockquote>« {E(t)} »</blockquote><figcaption><b>{E(a)}</b><span>{G_LOGO}Avis Google</span></figcaption></figure>'
                    for a, n, t in (items or AVIS))
    return f"""<section class="sec {cls}"><div class="wrap avis">
<div class="avis-side rv">{eyebrow('Avis clients')}<h2>Ce que disent <em>nos clients</em></h2>
<div class="avis-score"><b>{GOOGLE_NOTE}</b><div>{stars(5)}<span>{GOOGLE_NB} avis sur Google</span></div></div>
<a class="btn btn-ghost" href="{GOOGLE_URL}" target="_blank" rel="noopener">{G_LOGO}Voir tous les avis</a></div>
<div class="avis-grid">{cards}</div></div></section>"""

# ------------------------------------------------------------------ formulaire
def form_card(source, preset=None, title='Votre devis gratuit', sub='Réponse par téléphone ou e-mail. Gratuit et sans engagement.'):
    preview_attr = f' data-preview="{u("merci/")}"' if PREVIEW else ''
    projets = ''.join(f'<label class="opt"><input type="radio" name="Projet" value="{E(l)}" required{" checked" if k == preset else ""}><span>{E(l)}</span></label>' for k, l in FORM_PROJETS)
    biens = ''.join(f'<label class="opt"><input type="radio" name="Bien" value="{E(b)}"><span>{E(b)}</span></label>' for b in FORM_BIENS)
    note = '<p class="preview-note">Aperçu : l’envoi est simulé. Une fois en ligne, la demande arrive par e-mail.</p>' if PREVIEW else ''
    return f"""<form class="form-card devis" id="devis-form" method="post" action="{u('contact.php')}" enctype="multipart/form-data"{preview_attr}>
 <h3>{E(title)}</h3><p class="sub">{E(sub)}</p>
 <div class="progress" aria-hidden="true"><span></span><span></span><span></span></div>
 <p class="f-alert" role="alert" hidden></p>
 <input type="hidden" name="Source" value="{E(source)}"><input type="hidden" name="_t" value=""><input type="hidden" name="gclid" value=""><input type="hidden" name="utm" value="">
 <div class="hp" aria-hidden="true"><label>Ne pas remplir <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
 <div class="f-step">
  <fieldset><legend>Votre projet</legend><div class="opts" data-need-one>{projets}</div></fieldset>
  <fieldset><legend>Votre bien</legend><div class="opts opts-4">{biens}</div></fieldset>
  <p class="f-err">Choisissez le type de projet.</p>
  <div class="f-nav"><button class="btn btn-gold" type="button" data-next>Continuer {I['arrow']}</button></div>
 </div>
 <div class="f-step">
  <div class="fld"><label for="f-commune">Commune ou station du chantier</label><input id="f-commune" name="Commune" required autocomplete="address-level2" placeholder="Ex. La Toussuire, Saint-Jean-de-Maurienne"></div>
  <div class="fld"><label for="f-msg">Votre projet en quelques mots <i>(facultatif)</i></label><textarea id="f-msg" name="Message" placeholder="Ex. appartement de 35 m² à rénover, dressing sous pente, 4 fenêtres à changer…"></textarea></div>
  <div class="row"><div class="fld"><label for="f-delai">Démarrage souhaité</label><select id="f-delai" name="Délai"><option>Dès que possible</option><option>Dans 1 à 3 mois</option><option>Dans 3 à 6 mois</option><option>Plus tard / je me renseigne</option></select></div>
  <div class="fld"><label for="f-photos">Photos ou plans <i>(facultatif)</i></label><input id="f-photos" type="file" name="photos[]" accept="image/*,application/pdf" multiple></div></div>
  <p class="f-err">Indiquez la commune ou la station du chantier.</p>
  <div class="f-nav"><button class="btn btn-ghost" type="button" data-prev>Retour</button><button class="btn btn-gold" type="button" data-next>Continuer {I['arrow']}</button></div>
 </div>
 <div class="f-step">
  <div class="fld"><label for="f-nom">Nom et prénom</label><input id="f-nom" name="Nom" required autocomplete="name"></div>
  <div class="row"><div class="fld"><label for="f-tel">Téléphone</label><input id="f-tel" name="Téléphone" type="tel" required autocomplete="tel" pattern="[0-9 +.()-]{{10,}}" placeholder="06 12 34 56 78"></div>
  <div class="fld"><label for="f-mail">E-mail <i>(facultatif)</i></label><input id="f-mail" name="Email" type="email" autocomplete="email"></div></div>
  <p class="f-err">Indiquez votre nom et un numéro de téléphone valide.</p>
  <div class="f-nav"><button class="btn btn-ghost" type="button" data-prev>Retour</button><button class="btn btn-gold" type="submit">Recevoir mon devis</button></div>
  <p class="consent">Vos informations servent uniquement à étudier votre demande. <a href="{u('confidentialite/')}">Confidentialité</a></p>
 </div>
 <p class="f-or">Plus simple ? <a href="{WHATSAPP}" target="_blank" rel="noopener">Écrivez-nous sur WhatsApp</a></p>
 {note}
</form>"""

def pro_form():
    preview_attr = f' data-preview="{u("merci/")}"' if PREVIEW else ''
    metiers = ''.join(f'<label class="opt"><input type="radio" name="Métier" value="{E(m)}" required><span>{E(m)}</span></label>' for m in PRO_METIERS)
    note = '<p class="preview-note">Aperçu : l’envoi est simulé. Une fois en ligne, la demande arrive par e-mail.</p>' if PREVIEW else ''
    return f"""<form class="form-card devis pro" id="devis-form" method="post" action="{u('contact.php')}" enctype="multipart/form-data"{preview_attr}>
 <h3>Présentez-vous</h3><p class="sub">Nous vous rappelons pour parler de vos projets.</p>
 <p class="f-alert" role="alert" hidden></p>
 <input type="hidden" name="Source" value="Architectes et professionnels"><input type="hidden" name="Projet" value="Partenariat professionnel"><input type="hidden" name="_t" value=""><input type="hidden" name="gclid" value=""><input type="hidden" name="utm" value="">
 <div class="hp" aria-hidden="true"><label>Ne pas remplir <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
 <div class="f-step">
  <fieldset><legend>Votre activité</legend><div class="opts" data-need-one>{metiers}</div></fieldset>
  <div class="row"><div class="fld"><label for="p-soc">Société</label><input id="p-soc" name="Société" autocomplete="organization"></div>
  <div class="fld"><label for="p-nom">Nom et prénom</label><input id="p-nom" name="Nom" required autocomplete="name"></div></div>
  <div class="row"><div class="fld"><label for="p-tel">Téléphone</label><input id="p-tel" name="Téléphone" type="tel" required autocomplete="tel" pattern="[0-9 +.()-]{{10,}}" placeholder="06 12 34 56 78"></div>
  <div class="fld"><label for="p-mail">E-mail</label><input id="p-mail" name="Email" type="email" autocomplete="email"></div></div>
  <div class="fld"><label for="p-msg">Vos projets en quelques mots <i>(facultatif)</i></label><textarea id="p-msg" name="Message" placeholder="Ex. rénovation d’appartements en station, lot menuiserie sur un chalet, plans à chiffrer…"></textarea></div>
  <div class="fld"><label for="p-files">Plans ou descriptifs <i>(facultatif)</i></label><input id="p-files" type="file" name="photos[]" accept="image/*,application/pdf" multiple></div>
  <p class="f-err">Choisissez votre activité et indiquez votre nom et un numéro de téléphone valide.</p>
  <div class="f-nav"><button class="btn btn-gold" type="submit">Être rappelé {I['arrow']}</button></div>
  <p class="consent">Vos informations servent uniquement à vous recontacter. <a href="{u('confidentialite/')}">Confidentialité</a></p>
 </div>
 <p class="f-or">Plus simple ? <a href="{WHATSAPP}" target="_blank" rel="noopener">Écrivez-nous sur WhatsApp</a></p>
 {note}
</form>"""

def quote_section(source, preset=None, h2='Parlons de votre <em>projet</em>'):
    return f"""<section class="sec sec-dark" id="devis"><div class="wrap quote">
<div class="quote-side rv">{eyebrow('Devis gratuit')}<h2>{h2}</h2>
<p>Trois étapes, une minute. Nous revenons vers vous pour préciser le projet et établir un devis détaillé.</p>
<ul class="checks">
 <li>{I['check']}<span><b>Gratuit et sans engagement</b><br>Le devis détaille les interventions, les matériaux et le prix.</span></li>
 <li>{I['check']}<span><b>Photos bienvenues</b><br>Photos ou plans de votre bien nous aident à préparer l’étude.</span></li>
 <li>{I['check']}<span><b>Même à distance</b><br>Résidence secondaire : tout peut se préparer sans vous déplacer.</span></li>
</ul>
<div class="contact-lines"><a href="tel:{PHONE_INTL}">{I['phone']}{PHONE}</a><a href="{WHATSAPP}" target="_blank" rel="noopener">{I['wa']}WhatsApp</a><a href="mailto:{EMAIL}">{I['mail']}{EMAIL}</a></div>
</div><div class="rv">{form_card(source, preset)}</div></div></section>"""

def hero(h1, lead, photo, alt, crumbs=None, small=False, ctas=True, xl=False, cta=('Demander un devis gratuit', '#devis')):
    cr = ''
    if crumbs:
        cr = '<nav class="crumbs" aria-label="Fil d’Ariane"><a href="' + u() + '">Accueil</a><b>/</b>' + '<b>/</b>'.join(
            (f'<a href="{u(p)}">{E(n)}</a>' if k < len(crumbs) - 1 else f'<span aria-current="page">{E(n)}</span>') for k, (n, p) in enumerate(crumbs)) + '</nav>'
    c = ''
    if ctas:
        c = f'<div class="hero-ctas"><a class="btn btn-gold" href="{cta[1]}">{cta[0]} {I["arrow"]}</a><a class="btn btn-line" href="tel:{PHONE_INTL}">{I["phone"]}{PHONE}</a></div>'
    foot = f'<div class="hero-foot">{reas_list()}<span class="scroll-cue" aria-hidden="true">Défiler</span></div>' if ctas else ''
    cls = ' hero-sm' if small else (' hero-xl' if xl else '')
    return f"""<section class="hero{cls}"><div class="hero-bg">{img(photo, alt, '100vw', eager=True)}</div><div class="wrap hero-wrap">
<div class="hero-main">{cr}{eyebrow(TAGLINE)}<h1>{h1}</h1><p class="lead">{lead}</p>{c}</div>{foot}</div></section>"""

# ================================================================== PAGES
def build_home():
    s = SERVICES
    body = hero('Donnez vie à vos projets, <em>nous réalisons le reste</em>',
                'Rénovation clé en main, menuiserie et agencement sur mesure en Maurienne. BATINOVA transforme votre appartement, votre chalet ou votre maison, en station comme en vallée.',
                'habillage-decor-alpin', 'Chambre de chalet habillée de bois avec décor de montagne', xl=True)
    body += band()
    body += f"""<section class="sec"><div class="wrap">{intro('Nos savoir-faire', 'Six métiers, <em>un seul interlocuteur</em>', 'De la rénovation complète à la pose d’une porte, nous coordonnons votre projet du premier croquis aux finitions.')}
{service_cards()}</div></section>"""
    body += f"""<section class="sec sec-cream"><div class="wrap split">
<div class="split-img tall rv">{img('porte-bois', 'Porte intérieure en bois à lames horizontales', '(max-width:960px) 100vw, 50vw')}</div>
<div class="rv">{eyebrow('Pourquoi BATINOVA')}<h2>À vos côtés, <em>même à distance</em></h2>
<p>Particuliers, propriétaires de résidences secondaires, investisseurs ou professionnels : un interlocuteur principal coordonne les interventions et suit avec vous les choix de matériaux et de finitions.</p>
<ol class="numlist">{''.join(f'<li><span>0{k + 1}</span><div><b>{E(t)}</b><p>{E(p)}</p></div></li>' for k, (_, t, p) in enumerate(ATOUTS))}</ol>
<div class="btns"><a class="btn btn-dark" href="#devis">Parler de mon projet {I['arrow']}</a><a class="btn btn-ghost" href="{u(PRO_SLUG)}">Vous êtes architecte ou pro ?</a></div></div></div></section>"""
    body += f"""<section class="sec"><div class="wrap">{intro('Au fil des chantiers', 'Nos <em>réalisations</em>', 'Habillages bois, verrières, portes et mobilier sur mesure réalisés en Maurienne.')}
{gallery()}<p class="more-row"><a class="btn btn-ghost" href="{u('nos-realisations/')}">Voir toutes les réalisations {I['arrow']}</a></p></div></section>"""
    body += avis_section()
    body += f"""<section class="sec sec-dark"><div class="wrap">{intro('Méthode', 'Du premier échange <em>aux finitions</em>')}{steps()}</div></section>"""
    body += zone_section('#devis')
    body += faq_section('Questions fréquentes', 'Vos questions, <em>nos réponses</em>', FAQ_GENERALE)
    body += quote_section('Accueil')
    schema = [org_schema(), faq_schema(FAQ_GENERALE)]
    write('', head('Rénovation et menuiserie en Maurienne | BATINOVA',
                   'Rénovation clé en main, menuiserie intérieure et extérieure, bardage bois et cuisines en Maurienne, de La Toussuire à Saint-Jean-de-Maurienne. Devis gratuit.',
                   '', schema=schema, preload='habillage-decor-alpin') + header() + body + footer())

# [grande case paysage, case haute portrait, petite, petite]
GAL_BY = {
 'renovation': ['piece-de-vie', 'verriere', 'habillage-decor-alpin', 'habillage-fenetre'],
 'interieur': ['plan-hero', 'verriere', 'porte-bois', 'chevet-bois'],
 'exterieur': ['habillage-fenetre', 'porte-bois', 'habillage-decor-alpin', 'piece-de-vie'],
 'bardage': ['habillage-fenetre', 'porte-bois', 'habillage-decor-alpin', 'plan-hero'],
 'habillage': ['habillage-decor-alpin', 'porte-bois', 'habillage-fenetre', 'plan-hero'],
 'cuisine': ['plan-hero', 'verriere', 'piece-de-vie', 'porte-bois'],
}
GAL4 = ['w2 h2', 'h2', '', '']

def build_service(s):
    k = s['k']
    faqs = s['faq'] + FAQ_GENERALE[:2]
    body = hero(s['h1'], s['lead'], s.get('hero', s['photo']), s['alt'], crumbs=[(s['name'], s['slug'])])
    body += band()
    body += f"""<section class="sec"><div class="wrap">{intro('Les prestations en détail', E(s['name']) + ' : <em>ce que nous réalisons</em>')}
{tiles(s['items'], ITEM_ICONS[k])}</div></section>"""
    body += f"""<section class="sec sec-cream"><div class="wrap split">
<div class="rv">{eyebrow('Pour qui, pour quoi')}<h2>Un projet pensé <em>pour votre bien</em></h2>
<p>{E(s['lead'])}</p>
<ol class="numlist">{''.join(f'<li><span>0{k + 1}</span><div><b>{E(t)}</b><p>{E(p)}</p></div></li>' for k, (_, t, p) in enumerate(ATOUTS[:3]))}</ol>
<ul class="tags">{''.join(f'<li>{E(t)}</li>' for t in s['for'])}</ul></div>
<div class="split-img rv">{img(s.get('photo2', s['photo']), s['alt'], '(max-width:960px) 100vw, 50vw')}</div></div></section>"""
    body += f"""<section class="sec"><div class="wrap">{intro('Réalisations', 'Quelques <em>chantiers</em>')}{gallery(GAL_BY[k], GAL4)}</div></section>"""
    body += avis_section()
    body += f"""<section class="sec sec-dark"><div class="wrap">{intro('Méthode', 'Comment se déroule <em>votre projet</em>')}{steps()}</div></section>"""
    body += zone_section('#devis')
    body += faq_section('Questions fréquentes', 'Vos questions, <em>nos réponses</em>', faqs)
    body += quote_section(s['name'], k)
    body += f"""<section class="sec sec-cream"><div class="wrap">{intro('Nos autres services', 'Tout votre projet, <em>au même endroit</em>')}{service_cards(exclude=k)}</div></section>"""
    schema = [org_schema(), faq_schema(faqs), crumb_schema([('Accueil', ''), (s['name'], s['slug'])]),
              {"@context": "https://schema.org", "@type": "Service", "name": s['name'], "serviceType": s['name'], "url": absu(s['slug']),
               "provider": {"@id": DOMAIN + "/#entreprise"}, "areaServed": "Vallée de la Maurienne, Savoie", "description": s['desc']}]
    write(s['slug'], head(s['title'], s['desc'], s['slug'], schema=schema, preload=s.get('hero', s['photo'])) + header(s['slug']) + body + footer())

def build_lp(s):
    k = s['k']
    faqs = s['faq'] + [FAQ_GENERALE[0], FAQ_GENERALE[2]]
    body = f"""<section class="hero hero-lp"><div class="hero-bg">{img(s.get('hero', s['photo']), s['alt'], '100vw', eager=True)}</div><div class="wrap hero-wrap">
<div class="hero-main">{eyebrow('BATINOVA · Maurienne')}<h1>{s['lp_h1']}</h1><p class="lead">{E(s['lp_lead'])}</p>{reas_list()}
<p class="hero-call">Vous préférez appeler ?<a href="tel:{PHONE_INTL}">{PHONE}</a></p></div>
<div id="devis">{form_card('LP ' + s['name'], k, title='Devis gratuit en 1 minute')}</div></div></section>"""
    body += band()
    body += f"""<section class="sec"><div class="wrap">{intro('Ce que nous réalisons', E(s['name']) + ' <em>en Maurienne</em>')}{tiles(s['items'], ITEM_ICONS[k])}</div></section>"""
    body += f"""<section class="sec sec-cream"><div class="wrap">{intro('Nos réalisations', 'Le travail <em>en images</em>')}{gallery(GAL_BY[k], GAL4)}</div></section>"""
    body += avis_section('')
    body += f"""<section class="sec sec-dark"><div class="wrap">{intro('Pourquoi BATINOVA', 'Un interlocuteur, <em>du devis aux finitions</em>')}{atouts_tiles()}</div></section>"""
    body += f"""<section class="sec"><div class="wrap">{intro('Méthode', 'Trois étapes, <em>c’est tout</em>')}{steps()}</div></section>"""
    body += zone_section('#devis')
    body += faq_section('Questions fréquentes', 'Avant de <em>vous lancer</em>', faqs)
    body += cta_band(lp=True)
    title = s['title'].replace(' | BATINOVA', '').replace('Fenêtres et menuiserie extérieure', 'Remplacement de fenêtres')
    write(s['lp'], head(f'Devis {title[0].lower() + title[1:]} | BATINOVA', s['desc'], s['lp'], schema=[faq_schema(faqs)], index=False, preload=s.get('hero', s['photo']))
          + header(lp=True) + body + footer(lp=True), sitemap=False)

PRO_SLUG = 'architectes-professionnels/'
def build_pro():
    body = hero('Architectes et professionnels : <em>un partenaire fiable en Maurienne</em>',
                'Architectes, maîtres d’œuvre, agences et conciergeries : confiez-nous l’exécution de vos chantiers de rénovation, de menuiserie et d’agencement, en station comme en vallée.',
                'interieur-triptyque', 'Verrière, porte en bois et chevet sur mesure réalisés par BATINOVA', crumbs=[('Architectes et professionnels', PRO_SLUG)],
                cta=('Devenir partenaire', '#devis'))
    body += band()
    body += f"""<section class="sec"><div class="wrap">{intro('Pour qui', 'Vous concevez, <em>nous réalisons</em>', 'Nous travaillons aux côtés des professionnels qui portent des projets en Maurienne.')}
{tiles(PRO_CIBLES)}</div></section>"""
    body += f"""<section class="sec sec-cream"><div class="wrap split">
<div class="split-img tall rv">{img('verriere', 'Verrière intérieure à cadre noir', '(max-width:960px) 100vw, 50vw')}</div>
<div class="rv">{eyebrow('Travailler ensemble')}<h2>Ce que nous vous <em>apportons</em></h2>
<p>Un artisan disponible et joignable, qui connaît les contraintes des chantiers de montagne : accès en station, résidences vacantes, saisons.</p>
<ol class="numlist">{''.join(f'<li><span>0{k + 1}</span><div><b>{E(t)}</b><p>{E(p)}</p></div></li>' for k, (t, p) in enumerate(PRO_ATOUTS))}</ol>
<a class="btn btn-dark" href="#devis">Nous présenter un projet {I['arrow']}</a></div></div></section>"""
    body += f"""<section class="sec"><div class="wrap">{intro('Nos savoir-faire', 'Six métiers, <em>un seul interlocuteur</em>')}{service_cards()}</div></section>"""
    body += avis_section()
    body += f"""<section class="sec sec-dark" id="devis"><div class="wrap quote">
<div class="quote-side rv">{eyebrow('Partenariat')}<h2>Parlons de <em>vos projets</em></h2>
<p>Quelques informations suffisent. Nous vous rappelons pour faire connaissance et voir comment travailler ensemble.</p>
<ul class="checks">
 <li>{I['check']}<span><b>Plans et descriptifs bienvenus</b><br>Joignez-les au formulaire pour un premier chiffrage.</span></li>
 <li>{I['check']}<span><b>Toute la Maurienne</b><br>De Saint-Jean-de-Maurienne aux stations.</span></li>
</ul>
<div class="contact-lines"><a href="tel:{PHONE_INTL}">{I['phone']}{PHONE}</a><a href="{WHATSAPP}" target="_blank" rel="noopener">{I['wa']}WhatsApp</a><a href="mailto:{EMAIL}">{I['mail']}{EMAIL}</a></div>
</div><div class="rv">{pro_form()}</div></div></section>"""
    body += faq_section('Questions fréquentes', 'Avant de <em>travailler ensemble</em>', PRO_FAQ)
    schema = [org_schema(), faq_schema(PRO_FAQ), crumb_schema([('Accueil', ''), ('Architectes et professionnels', PRO_SLUG)])]
    write(PRO_SLUG, head('Artisan partenaire des architectes en Maurienne | BATINOVA',
          'Architectes, maîtres d’œuvre, agences et conciergeries : BATINOVA réalise vos chantiers de rénovation, menuiserie et agencement en Maurienne.',
          PRO_SLUG, schema=schema, preload='interieur-triptyque') + header(PRO_SLUG) + body + footer())

def build_realisations():
    body = hero('Nos <em>réalisations</em>', 'Menuiserie intérieure, habillages bois et agencements sur mesure réalisés par BATINOVA en Maurienne.',
                'plan-hero', 'Plan de travail en bois et décor de montagne', crumbs=[('Nos réalisations', 'nos-realisations/')], small=True, ctas=False)
    body += f"""<section class="sec"><div class="wrap">{gallery()}</div></section>"""
    body += cta_band()
    write('nos-realisations/', head('Réalisations de rénovation et de menuiserie | BATINOVA',
          'Habillages bois, verrières, portes intérieures et mobilier sur mesure réalisés par BATINOVA en Maurienne.', 'nos-realisations/',
          schema=[org_schema(), crumb_schema([('Accueil', ''), ('Nos réalisations', 'nos-realisations/')])], preload='plan-hero')
          + header('nos-realisations/') + body + footer())

def build_contact():
    body = hero('Demande de <em>devis gratuit</em>', 'Présentez votre projet en trois étapes. BATINOVA intervient à La Toussuire, à Saint-Jean-de-Maurienne et dans toute la vallée.',
                'verriere', 'Verrière intérieure à cadre noir', crumbs=[('Contact', 'contact/')], small=True, ctas=False)
    body += quote_section('Contact', h2='Votre projet, <em>en une minute</em>')
    body += zone_section('#devis')
    write('contact/', head('Devis rénovation et menuiserie en Maurienne | BATINOVA',
          'Demandez votre devis gratuit : rénovation, menuiserie, bardage bois ou cuisine en Maurienne. Téléphone, WhatsApp ou formulaire.', 'contact/',
          schema=[org_schema()], preload='verriere') + header('contact/') + body + footer())

def simple_page(path, title, desc, h1, content, index=True):
    body = f"""<section class="hero hero-sm hero-plain"><div class="wrap hero-wrap"><div class="hero-main"><nav class="crumbs"><a href="{u()}">Accueil</a><b>/</b><span>{E(h1)}</span></nav><h1>{E(h1)}</h1></div></div></section>
<section class="sec"><div class="wrap prose">{content}</div></section>"""
    write(path, head(title, desc, path, index=index) + header() + body + footer(), sitemap=index)

def build_legal():
    L = LEGAL
    rows = [('Raison sociale', L['raison']), ('Siège social', L['siege']), ('Immatriculation', L['siren']), ('Capital social', L['capital']),
            ('TVA intracommunautaire', L['tva']), ('Directeur de la publication', L['directeur']), ('Assurance', L['assurance'])]
    lst = ''.join(f'<li><b>{a} :</b> {E(b)}</li>' for a, b in rows if b)
    med = f'<h2>Médiation de la consommation</h2><p>{E(L["mediateur"])}</p>' if L['mediateur'] else ''
    simple_page('mentions-legales/', 'Mentions légales | BATINOVA', 'Mentions légales du site batinova-renov.fr.', 'Mentions légales', f"""
<h2>Éditeur du site</h2><ul>{lst}<li><b>Téléphone :</b> {PHONE}</li><li><b>E-mail :</b> <a href="mailto:{EMAIL}">{EMAIL}</a></li></ul>
<h2>Hébergement</h2><p>{E(HOST)}.</p>{med}
<h2>Propriété intellectuelle</h2><p>Les textes, photos et logos de ce site appartiennent à BATINOVA. Toute reproduction sans autorisation écrite est interdite.</p>
<h2>Données personnelles</h2><p>Voir notre <a href="{u('confidentialite/')}">politique de confidentialité</a>.</p>""", index=False)

def build_privacy():
    simple_page('confidentialite/', 'Politique de confidentialité | BATINOVA', 'Comment BATINOVA traite les données transmises par le formulaire de devis.', 'Politique de confidentialité', f"""
<p>BATINOVA accorde une importance particulière à la protection de vos données personnelles.</p>
<h2>Données collectées</h2><p>Lorsque vous nous contactez par le formulaire, par téléphone, par e-mail ou par WhatsApp, nous pouvons recueillir : nom et prénom, téléphone, adresse e-mail, commune du chantier, description du projet et les photos ou plans que vous choisissez d’envoyer.</p>
<h2>Utilisation</h2><ul><li>répondre à votre demande ;</li><li>échanger avec vous au sujet de votre projet ;</li><li>préparer et vous transmettre un devis ;</li><li>assurer le suivi commercial de votre demande.</li></ul>
<h2>Base légale</h2><p>Le traitement repose sur votre demande de devis et sur les mesures précontractuelles nécessaires à son établissement.</p>
<h2>Destinataires</h2><p>Les informations sont destinées à BATINOVA et aux prestataires techniques nécessaires au fonctionnement du site (hébergeur, messagerie, outil de suivi des demandes). Elles ne sont jamais vendues.</p>
<h2>Durée de conservation</h2><p>Les données des demandes sans suite sont conservées au plus trois ans après le dernier contact.</p>
<h2>Mesure d’audience et publicité</h2><p>Le site peut utiliser des outils de Google (Google Tag Manager, Google Ads) pour mesurer l’efficacité de nos annonces, par exemple le nombre de demandes de devis reçues après un clic.</p>
<h2>Vos droits</h2><p>Vous disposez d’un droit d’accès, de rectification, d’effacement, de limitation et d’opposition. Écrivez-nous à <a href="mailto:{EMAIL}">{EMAIL}</a>. Vous pouvez aussi saisir la CNIL (cnil.fr).</p>
<h2>Responsable du traitement</h2><p>BATINOVA SAS{(', ' + LEGAL['siege']) if LEGAL['siege'] else ''}.</p>""")

def build_merci():
    body = f"""<section class="sec"><div class="wrap merci"><div class="ico">{I['check']}</div>
<h1>Merci, votre demande est <em>bien envoyée</em></h1>
<p>Nous l’étudions et revenons vers vous rapidement pour préciser votre projet. Pour aller plus vite, vous pouvez nous envoyer des photos de votre bien sur WhatsApp.</p>
<div class="hero-ctas" style="justify-content:center;margin-top:26px"><a class="btn btn-wa" href="{WHATSAPP}" target="_blank" rel="noopener">{I['wa']}Envoyer des photos</a><a class="btn btn-ghost" href="{u()}">Retour au site</a></div>
</div></section>"""
    write('merci/', head('Demande envoyée | BATINOVA', 'Votre demande de devis a bien été envoyée.', 'merci/', index=False) + header() + body + footer(), sitemap=False)

def build_404():
    body = f"""<section class="sec"><div class="wrap merci"><h1>Page <em>introuvable</em></h1><p>Cette page n’existe pas ou a été déplacée.</p>
<div class="hero-ctas" style="justify-content:center"><a class="btn btn-gold" href="{u()}">Retour à l’accueil</a><a class="btn btn-ghost" href="{u('contact/')}">Demander un devis</a></div></div></section>"""
    write('404.html', head('Page introuvable | BATINOVA', 'Page introuvable.', '404.html', index=False) + header() + body + footer(), sitemap=False)

# ------------------------------------------------------------------ fichiers techniques
HTACCESS = r"""# BATINOVA — Apache (Infomaniak)
Options -Indexes
DirectoryIndex index.html
ErrorDocument 404 /404.html
RewriteEngine On
RewriteCond %{HTTPS} off
RewriteRule ^(.*)$ https://%{HTTP_HOST}/$1 [R=301,L]
RewriteCond %{HTTP_HOST} ^www\.(.+)$ [NC]
RewriteRule ^(.*)$ https://%1/$1 [R=301,L]

# Anciennes adresses WordPress
RewriteRule ^122-2/?$ /confidentialite/ [R=301,L]
RewriteRule ^hello-world/?$ / [R=301,L]
RewriteRule ^category/ / [R=301,L]
RewriteRule ^author/ / [R=301,L]
RewriteRule ^(feed|comments/feed)/?$ / [R=301,L]
RewriteRule ^(sitemap_index|page-sitemap|post-sitemap|category-sitemap)\.xml$ /sitemap.xml [R=301,L]
RewriteRule ^wp-(admin|login\.php) / [R=301,L]

<IfModule mod_deflate.c>
  AddOutputFilterByType DEFLATE text/html text/css application/javascript application/json image/svg+xml application/xml
</IfModule>
<IfModule mod_expires.c>
  ExpiresActive On
  ExpiresByType image/webp "access plus 1 year"
  ExpiresByType image/png "access plus 1 year"
  ExpiresByType image/jpeg "access plus 1 year"
  ExpiresByType font/woff2 "access plus 1 year"
  ExpiresByType text/css "access plus 1 year"
  ExpiresByType application/javascript "access plus 1 year"
  ExpiresByType text/html "access plus 0 seconds"
</IfModule>
<IfModule mod_headers.c>
  Header always set X-Content-Type-Options "nosniff"
  Header always set Referrer-Policy "strict-origin-when-cross-origin"
  Header always set Strict-Transport-Security "max-age=31536000"
</IfModule>
"""

def build_files():
    if PREVIEW:
        open(os.path.join(OUT, 'robots.txt'), 'w').write('User-agent: *\nDisallow: /\n')
    else:
        open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nDisallow: /devis/\nDisallow: /merci/\n\nSitemap: {DOMAIN}/sitemap.xml\n')
        open(os.path.join(OUT, '.htaccess'), 'w').write(HTACCESS)
        shutil.copy(os.path.join(ROOT, 'src/contact.php'), os.path.join(OUT, 'contact.php'))
    prio = {'': '1.0'}
    urls = ''.join(f'<url><loc>{absu(p)}</loc><lastmod>{TODAY}</lastmod><priority>{prio.get(p, "0.8" if p in [s["slug"] for s in SERVICES] else "0.5")}</priority></url>' for p in SITEMAP)
    open(os.path.join(OUT, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    if PREVIEW: open(os.path.join(OUT, '.nojekyll'), 'w').write('')

def main():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copytree(os.path.join(ROOT, 'assets/img'), os.path.join(OUT, 'assets/img'), ignore=shutil.ignore_patterns('sizes.json'))
    shutil.copytree(os.path.join(ROOT, 'assets/fonts'), os.path.join(OUT, 'assets/fonts'))
    os.makedirs(os.path.join(OUT, 'assets/css')); os.makedirs(os.path.join(OUT, 'assets/js'))
    shutil.copy(os.path.join(ROOT, 'src/site.css'), os.path.join(OUT, 'assets/css/site.css'))
    shutil.copy(os.path.join(ROOT, 'src/site.js'), os.path.join(OUT, 'assets/js/site.js'))
    shutil.copy(os.path.join(ROOT, 'favicon.ico'), os.path.join(OUT, 'favicon.ico'))
    build_home()
    for s in SERVICES:
        build_service(s); build_lp(s)
    build_realisations(); build_pro(); build_contact(); build_legal(); build_privacy(); build_merci(); build_404()
    build_files()
    n = sum(len(f) for _, _, f in os.walk(OUT))
    print(f'{"Aperçu" if PREVIEW else "Production"} : {OUT} ({n} fichiers, {len(SITEMAP)} pages indexables)')

if __name__ == '__main__':
    main()
