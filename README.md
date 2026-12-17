# BATINOVA – refonte de batinova-renov.fr (V1, hors WordPress)

Client de Julien Favreau (Système Devis). Contact : Hugo Simon, président de BATINOVA SAS.
Site statique (HTML/CSS/JS, sans CMS) généré par `build.py` à partir de `src/data.py`.

- Aperçu (non indexé, envoi du formulaire simulé) : https://cleanibat.github.io/batinova-site/
- Production : `python3 build.py` → `dist/` (à déployer chez Infomaniak, `.htaccess` et `contact.php` inclus)
- Aperçu : `python3 build.py --preview` → `docs/` (servi par GitHub Pages)
- Images : `python3 tools/images.py` (WebP 480/960/1600 depuis `sources/`, photos du WordPress actuel)
- Carte de la zone : `python3 tools/carte.py` (53 communes des 5 intercommunalités de Maurienne, geo.api.gouv.fr ; Arc et routes © OpenStreetMap)

## Arborescence
| Page | Adresse | Rôle |
|---|---|---|
| Accueil | `/` | SEO |
| Rénovation clé en main | `/renovation-cle-en-main/` (adresse WP conservée) | SEO |
| Menuiserie intérieure | `/menuiserie-interieure/` (conservée) | SEO |
| Menuiserie extérieure | `/menuiserie-exterieure/` (conservée) | SEO |
| Bardage extérieur | `/bardage-exterieur/` (nouvelle) | SEO |
| Habillage bois intérieur | `/habillage-bois-interieur/` (nouvelle) | SEO |
| Cuisines sur mesure | `/cuisine-sur-mesure/` (nouvelle) | SEO |
| Réalisations, Contact | `/nos-realisations/`, `/contact/` (conservées) | SEO |
| Page architectes et pros | `/architectes-professionnels/` | Partenaires (architectes, maîtres d'œuvre, agences, conciergeries) : formulaire pro, Source « Architectes et professionnels », activité et société ajoutées au message |
| 6 landing pages Google Ads | `/devis/renovation/`, `/devis/menuiserie-interieure/`, `/devis/menuiserie-exterieure/`, `/devis/bardage-exterieur/`, `/devis/habillage-bois/`, `/devis/cuisine/` | Ads : sans menu, formulaire dans le hero, noindex |
| Mentions légales, Confidentialité, Merci, 404 | | |

Redirections 301 (`.htaccess`) : `/122-2/` → `/confidentialite/`, `/hello-world/`, `/category/*`, `/author/*`, flux RSS et anciens sitemaps Rank Math.

## Conversion et suivi
- Formulaire en 3 étapes (projet + bien → commune, message, photos → nom, téléphone, e-mail facultatif), `id="devis-form"` pour le déclencheur GTM natif.
- `contact.php` : CSV hors du dossier public (`leads_batinova.csv`), e-mail à contact@batinova-renov.fr avec photos jointes, copie cachée à Aymeric, redirection `/merci/`. `?test=1` = envoi à Aymeric seulement.
- `gclid` / `utm_*` gardés 90 jours et joints à la demande (origine visible dans l'e-mail et le CSV).
- `$WEBHOOK` dans `contact.php` : URL du scénario Make vers le CRM Google Sheet (à créer).
- Barre mobile fixe Appeler / WhatsApp / Devis. GTM : renseigner `GTM_ID` dans `src/data.py`.
- Ancien site : balise `AW-17750205208` (ancien compte Ads), non reprise : le suivi passera par GTM sur le nouveau compte.

## À fournir avant la mise en ligne
1. Accès Infomaniak (FTP/SSH de l'hébergement web) : en attente de Hugo.
2. Mentions légales (`LEGAL` dans `src/data.py`, lignes masquées tant que vides) : capital social, n° de TVA, assureur décennale, médiateur de la consommation.
3. Cuisines : confirmer avec Hugo qu'il assure la pose (page écrite « de l'étude à la pose »).
4. Photos à demander à Hugo : une vraie cuisine posée (priorité : la page et la LP cuisine montrent le plan de travail en L, faute de mieux), des fenêtres ou portes extérieures, un bardage de façade (la page bardage montre en attendant un gros plan de lames intérieures). Cadrage : chaque photo a un point de cadrage dans `FOCUS` (`src/data.py`) ; les recadrages `plan-travail`, `plan-hero` et le triptyque intérieur sont générés par `tools/images.py`.
5. Avis Google : 6 vrais avis affichés (fiche « Batinova SAS », 4,9/5, 12 avis relevés le 17/12/2026, `AVIS` dans `src/data.py`). Avis signés Simon écartés (même nom que Hugo). Mettre à jour la note et le nombre quand de nouveaux avis arrivent.
6. Bandeau cookies (Consent Mode v2) à ajouter en même temps que GTM.

`contact.php` n'a pas pu être exécuté en local (pas de PHP sur le Mac) : test réel à faire chez Infomaniak.
