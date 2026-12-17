# -*- coding: utf-8 -*-
"""Contenu du site BATINOVA. Tout le texte est ici ; build.py ne fait que la mise en page.
Sources : site WordPress actuel (batinova-renov.fr, relevé le 17/12/2026) et appel avec Hugo du 15/12/2026.
Règle : aucun avis, chiffre, certification ou garantie qui ne vienne pas du client.
"""

BRAND = 'BATINOVA'
TAGLINE = 'Rénovation & menuiserie en Maurienne'
DOMAIN = 'https://batinova-renov.fr'
PHONE = '07 43 33 23 23'
PHONE_INTL = '+33743332323'
WHATSAPP = 'https://wa.me/33743332323'
EMAIL = 'contact@batinova-renov.fr'
GTM_ID = ''          # ex. 'GTM-XXXXXXX' : à créer une fois le nouveau compte Google Ads de Hugo actif

# Mentions légales : à faire compléter par Hugo (lignes masquées tant que vides)
LEGAL = {
    'raison': 'BATINOVA, société par actions simplifiée (SAS)',
    'siege': '60 rue François Ier, 75008 Paris',          # annuaire-entreprises.data.gouv.fr, vérifié le 17/12/2026
    'siren': 'SIRET 944 289 115 00015 – RCS Paris 944 289 115',
    'capital': '',          # montant du capital social, à demander à Hugo
    'tva': '',              # n° de TVA intracommunautaire, à demander à Hugo
    'directeur': 'Hugo Simon, président',
    'assurance': '',        # assureur décennale + zone couverte (obligatoire dans le BTP si existante)
    'mediateur': '',        # médiateur de la consommation (obligatoire)
}
HOST = 'Infomaniak Network SA, rue Eugène-Marziano 25, 1227 Les Acacias (Genève), Suisse'

# ------------------------------------------------------------------ zone
ZONE_STATIONS = ['La Toussuire', 'Le Corbier', 'Saint-Sorlin-d’Arves', 'Saint-Jean-d’Arves', 'Les Bottières',
                 'Albiez-Montrond', 'Valloire', 'Valmeinier', 'Les Karellis', 'Aussois', 'Val-Cenis', 'Saint-François-Longchamp']
ZONE_VALLEE = ['Saint-Jean-de-Maurienne', 'Saint-Michel-de-Maurienne', 'Modane', 'La Chambre', 'Saint-Avre',
               'Hermillon', 'Pontamafrey', 'Villargondran', 'Saint-Julien-Montdenis', 'Orelle']
ZONE_ALL = ['Saint-Jean-de-Maurienne', 'La Toussuire', 'Le Corbier', 'Saint-Sorlin-d’Arves', 'Saint-Michel-de-Maurienne',
            'Valloire', 'Valmeinier', 'Modane', 'Albiez-Montrond', 'Les Karellis', 'Aussois', 'Val-Cenis', 'La Chambre']

# ------------------------------------------------------------------ services
# slug = adresse de la page SEO (adresses du WordPress conservées quand elles existent)
# lp = adresse de la landing page Google Ads (sans menu, noindex)
SERVICES = [
 {
  'k': 'renovation', 'slug': 'renovation-cle-en-main/', 'lp': 'devis/renovation/',
  'name': 'Rénovation clé en main', 'short': 'Rénovation',
  'form': 'Rénovation complète',
  'photo': 'piece-de-vie', 'alt': 'Pièce de vie rénovée, parquet clair et ouverture vers la cuisine',
  'card': 'Un seul interlocuteur pour repenser votre intérieur, coordonner les travaux et suivre les finitions.',
  'title': 'Rénovation clé en main en Maurienne | BATINOVA',
  'desc': 'Rénovation d’appartement ou de chalet en Maurienne, de La Toussuire à Saint-Jean-de-Maurienne. Un interlocuteur unique, suivi à distance. Devis gratuit.',
  'h1': 'Rénovation clé en main <em>en Maurienne</em>',
  'lead': 'Appartement en station, chalet ou maison dans la vallée : nous repensons votre intérieur, coordonnons les corps de métier et vous accompagnons jusqu’aux finitions, même si vous habitez loin.',
  'lp_h1': 'Rénover votre appartement ou chalet <em>en Maurienne</em>',
  'lp_lead': 'Un seul interlocuteur du premier rendez-vous à la réception. Nous coordonnons les travaux et vous envoyons l’avancement en photos.',
  'items': [
    ('Repenser les volumes', 'Revoir la circulation, ouvrir une pièce de vie ou gagner des couchages dans un appartement en station.'),
    ('Coordonner les travaux', 'Programme, ordre des interventions et choix des matériaux sont fixés ensemble avant le démarrage.'),
    ('Soigner les finitions', 'Sols, menuiseries et habillages s’accordent pour valoriser votre bien.'),
    ('Suivre à distance', 'Photos et points réguliers par WhatsApp quand vous n’êtes pas sur place.'),
  ],
  'for': ['Résidence secondaire', 'Location saisonnière', 'Achat à rénover', 'Résidence principale'],
  'faq': [
    ('Je n’habite pas en Maurienne, comment se passe le suivi ?', 'Un interlocuteur principal suit votre chantier. Il vous envoie l’avancement en photos et fait le point avec vous par téléphone ou WhatsApp à chaque étape.'),
    ('Combien coûte une rénovation d’appartement en station ?', 'Le prix dépend de la surface, de l’état du bien et des finitions choisies. Nous le chiffrons poste par poste dans un devis gratuit, après échange ou visite.'),
    ('Peut-on gagner des couchages dans un petit appartement ?', 'Souvent, oui : nous étudions la circulation, les rangements et les espaces perdus pour proposer un agencement adapté.'),
  ],
 },
 {
  'k': 'interieur', 'slug': 'menuiserie-interieure/', 'lp': 'devis/menuiserie-interieure/',
  'name': 'Menuiserie intérieure', 'short': 'Menuiserie intérieure',
  'form': 'Menuiserie intérieure',
  'photo': 'verriere', 'hero': 'interieur-triptyque', 'alt': 'Verrière intérieure à cadre noir entre deux pièces',
  'card': 'Dressings, rangements, portes, verrières et meubles sur mesure, dessinés pour votre intérieur.',
  'title': 'Menuiserie intérieure sur mesure en Maurienne | BATINOVA',
  'desc': 'Dressings, placards sous pente, portes, verrières et meubles en bois sur mesure en Maurienne et en station. Devis gratuit.',
  'h1': 'Menuiserie intérieure <em>sur mesure</em> en Maurienne',
  'lead': 'Du premier croquis au réglage des portes, chaque agencement se dessine autour de vos usages et des dimensions de votre intérieur.',
  'lp_h1': 'Menuiserie intérieure <em>sur mesure</em> en Maurienne',
  'lp_lead': 'Dressings, placards sous pente, portes, verrières et meubles en bois : fabriqués aux dimensions de votre appartement ou chalet.',
  'items': [
    ('Dressings et placards', 'Exploiter une sous-pente, aménager une entrée ou créer des placards à la bonne profondeur.'),
    ('Portes intérieures', 'Portes en bois, lames horizontales ou verticales, finition contemporaine ou montagnarde.'),
    ('Verrières', 'Faire passer la lumière entre deux pièces sans perdre la séparation.'),
    ('Meubles sur mesure', 'Chevets, plans, têtes de lit et rangements intégrés à l’espace disponible.'),
  ],
  'for': ['Dressing', 'Placard sous pente', 'Porte intérieure', 'Verrière', 'Meuble en bois'],
  'faq': [
    ('Fabriquez-vous des meubles aux dimensions exactes ?', 'Oui. Nous relevons les cotes sur place et dessinons chaque élément pour l’espace réel : sous-pente, niche, angle ou hauteur sous plafond réduite.'),
    ('Quelles finitions proposez-vous ?', 'Bois naturel, teinté ou peint, avec des lignes contemporaines ou un esprit montagne. Nous choisissons ensemble l’essence et la finition.'),
    ('Pouvez-vous intervenir dans un appartement occupé ?', 'Oui. Nous organisons le chantier pour limiter la gêne et protégeons les pièces pendant la pose.'),
  ],
 },
 {
  'k': 'exterieur', 'slug': 'menuiserie-exterieure/', 'lp': 'devis/menuiserie-exterieure/',
  'name': 'Menuiserie extérieure', 'short': 'Menuiserie extérieure',
  'form': 'Fenêtres et portes',
  'photo': 'habillage-fenetre', 'alt': 'Fenêtre en bois dans une pièce habillée de lames de bois',
  'card': 'Fenêtres, baies vitrées, portes d’entrée et volets adaptés au climat de montagne.',
  'title': 'Fenêtres et menuiserie extérieure en Maurienne | BATINOVA',
  'desc': 'Remplacement de fenêtres, baies vitrées, portes d’entrée et volets en Maurienne : PVC, bois ou aluminium. Devis gratuit.',
  'h1': 'Fenêtres et menuiserie extérieure <em>en Maurienne</em>',
  'lead': 'Remplacer vos anciennes menuiseries pour gagner en confort thermique, garder la lumière et résister au climat de montagne.',
  'lp_h1': 'Remplacement de fenêtres <em>en Maurienne</em>',
  'lp_lead': 'Fenêtres, baies vitrées, portes d’entrée et volets en PVC, bois ou aluminium, choisis selon l’exposition et l’altitude.',
  'items': [
    ('Fenêtres et baies vitrées', 'PVC, bois ou aluminium selon l’exposition, les dimensions et le caractère de la façade.'),
    ('Portes d’entrée', 'Confort d’utilisation, esthétique et étanchéité de votre entrée.'),
    ('Volets roulants et battants', 'Des protections adaptées aux ouvertures existantes et aux séjours saisonniers.'),
    ('Pose en rénovation', 'Remplacement dans l’existant, en appartement comme en chalet.'),
  ],
  'for': ['Fenêtres', 'Baie vitrée', 'Porte d’entrée', 'Volets'],
  'faq': [
    ('PVC, bois ou aluminium : que choisir en montagne ?', 'Cela dépend de l’exposition, des dimensions et du style du bâtiment. Nous comparons les options avec vous lors de l’étude, matériau par matériau.'),
    ('Faut-il une autorisation pour changer ses fenêtres ?', 'Si l’aspect extérieur change, une déclaration préalable en mairie peut être nécessaire, et l’accord de la copropriété en appartement. Nous vous indiquons les démarches.'),
    ('Intervenez-vous en station, en altitude ?', 'Oui, de Saint-Jean-de-Maurienne aux stations : La Toussuire, Le Corbier, Saint-Sorlin-d’Arves, Valloire et toute la vallée.'),
  ],
 },
 {
  'k': 'bardage', 'slug': 'bardage-exterieur/', 'lp': 'devis/bardage-exterieur/',
  'name': 'Bardage extérieur', 'short': 'Bardage',
  'form': 'Bardage extérieur',
  'photo': 'lames-bois', 'alt': 'Lames de bois verticales posées par BATINOVA',
  'card': 'Façades de chalet ou de maison habillées de lames de bois, en neuf comme en rénovation.',
  'title': 'Bardage bois extérieur en Maurienne | BATINOVA',
  'desc': 'Pose et rénovation de bardage bois sur façade de chalet ou de maison en Maurienne, en station comme en vallée. Devis gratuit.',
  'h1': 'Bardage bois extérieur <em>en Maurienne</em>',
  'lead': 'Le bardage habille et protège la façade de votre chalet ou de votre maison face au climat de montagne.',
  'lp_h1': 'Bardage bois pour votre façade <em>en Maurienne</em>',
  'lp_lead': 'Pose ou rénovation de bardage bois sur chalet et maison, en station comme dans la vallée.',
  'items': [
    ('Pose de bardage', 'Habiller une façade, une extension ou un pignon avec des lames de bois.'),
    ('Rénovation de bardage', 'Remplacer les lames abîmées ou refaire entièrement un bardage existant.'),
    ('Lames verticales ou horizontales', 'Sens et largeur des lames choisis selon le style du bâtiment.'),
    ('Aspect du bois', 'Brut ou teinté, choisi selon l’exposition et l’entretien que vous acceptez.'),
  ],
  'for': ['Façade de chalet', 'Maison', 'Extension', 'Pignon'],
  'faq': [
    ('Peut-on rénover un bardage existant ?', 'Oui. Selon son état, nous remplaçons les lames abîmées ou refaisons le bardage complet. Nous le voyons ensemble lors de la visite.'),
    ('Quelle essence de bois choisir ?', 'Le choix dépend de l’exposition, de l’aspect recherché et de l’entretien que vous acceptez. Nous vous présentons les options lors de l’étude.'),
    ('Un bardage demande-t-il une autorisation ?', 'Modifier l’aspect d’une façade demande en général une déclaration préalable en mairie. Nous vous indiquons la démarche selon votre commune.'),
  ],
 },
 {
  'k': 'habillage', 'slug': 'habillage-bois-interieur/', 'lp': 'devis/habillage-bois/',
  'name': 'Habillage bois intérieur', 'short': 'Habillage bois',
  'form': 'Habillage bois intérieur',
  'photo': 'habillage-decor-alpin', 'photo2': 'habillage-fenetre', 'alt': 'Chambre habillée de lames de bois verticales et soubassement en bois',
  'card': 'Murs, plafonds et soubassements en lames de bois, pour une ambiance chalet ou contemporaine.',
  'title': 'Habillage bois intérieur et lambris en Maurienne | BATINOVA',
  'desc': 'Habillage bois intérieur en Maurienne : lambris, murs et plafonds en bois, soubassements, décor alpin. Appartement ou chalet. Devis gratuit.',
  'h1': 'Habillage bois intérieur <em>en Maurienne</em>',
  'lead': 'Des lames de bois sur les murs, au plafond ou en soubassement donnent à la pièce son caractère montagne.',
  'lp_h1': 'Habillage bois et lambris <em>en Maurienne</em>',
  'lp_lead': 'Murs, plafonds et soubassements en bois, pour une ambiance chalet dans votre appartement ou votre chalet.',
  'items': [
    ('Murs en lames de bois', 'Un mur, une pièce ou tout un appartement habillé de bois, lames verticales ou horizontales.'),
    ('Plafonds', 'Un plafond en bois pour réchauffer une pièce de vie ou une chambre.'),
    ('Soubassements et encadrements', 'Un soubassement ou un cadre en bois qui structure la pièce et protège les murs.'),
    ('Décor alpin', 'Lames de bois associées à un décor de montagne pour une ambiance chalet.'),
  ],
  'for': ['Chambre', 'Séjour', 'Appartement en station', 'Chalet'],
  'faq': [
    ('Lambris ou habillage bois, quelle différence ?', 'C’est la même chose : des lames de bois posées sur les murs ou au plafond. On parle aussi de lambris.'),
    ('Peut-on habiller un seul mur ?', 'Oui : un pan de mur, un soubassement ou une pièce entière. Nous adaptons la surface à votre projet.'),
    ('Combien de temps dure la pose ?', 'Cela dépend de la surface et de la préparation des murs. Nous vous indiquons la durée dans le devis.'),
  ],
 },
 {
  'k': 'cuisine', 'slug': 'cuisine-sur-mesure/', 'lp': 'devis/cuisine/',
  'name': 'Cuisines sur mesure', 'short': 'Cuisine',
  'form': 'Cuisine',
  'photo': 'plan-travail', 'photo2': 'plan-hero', 'hero': 'plan-hero', 'alt': 'Plan de travail en bois en L sous un décor de montagne',
  'card': 'Cuisines et plans de travail pensés pour votre pièce, de l’étude à la pose.',
  'title': 'Cuisine sur mesure en Maurienne | BATINOVA',
  'desc': 'Cuisine équipée et plans de travail sur mesure en Maurienne : étude de la pièce, choix des façades, pose. Devis gratuit.',
  'h1': 'Cuisines sur mesure <em>en Maurienne</em>',
  'lead': 'Façades, plans de travail et rangements composés pour les gestes du quotidien et les dimensions de votre pièce, en appartement comme en chalet.',
  'lp_h1': 'Votre cuisine sur mesure <em>en Maurienne</em>',
  'lp_lead': 'Nous étudions votre pièce, vous aidons à choisir façades, plan de travail et rangements, puis nous posons la cuisine.',
  'items': [
    ('Étude de la pièce', 'Relevé des dimensions, des arrivées d’eau et d’électricité, et de vos usages.'),
    ('Façades et plans de travail', 'Bois, teintes et matériaux choisis ensemble, en accord avec le reste de l’intérieur.'),
    ('Rangements', 'Colonnes, tiroirs et placards organisés pour gagner de la place, même dans une petite cuisine.'),
    ('Pose', 'Installation et réglages, coordonnés avec les autres travaux si vous rénovez.'),
  ],
  'for': ['Cuisine d’appartement', 'Cuisine de chalet', 'Plan de travail', 'Rénovation de cuisine'],
  'faq': [
    ('Combien coûte une cuisine sur mesure ?', 'Le prix dépend de la longueur, des façades, du plan de travail et des équipements. Nous établissons un devis gratuit et détaillé après l’étude de votre pièce.'),
    ('Pouvez-vous refaire la cuisine d’un appartement en station ?', 'Oui. Nous adaptons l’implantation aux petites surfaces et organisons la pose selon vos dates de séjour ou de location.'),
    ('Gérez-vous aussi les autres travaux autour de la cuisine ?', 'Oui, dans le cadre d’une rénovation clé en main : sols, murs, menuiseries et habillages sont coordonnés avec la pose.'),
  ],
 },
]
SVC = {s['k']: s for s in SERVICES}

# ------------------------------------------------------------------ réalisations (légendes reprises du site actuel)
# Ordre pensé pour la galerie (paysage = grande case, portrait = case haute)
REALISATIONS = [
    ('habillage-decor-alpin', 'Habillage bois et décor alpin', 'Les lames verticales entourent la fenêtre et le soubassement accompagne le décor de montagne.'),
    ('verriere', 'Verrière intérieure à cadre noir', 'Six panneaux vitrés laissent passer la lumière entre deux pièces.'),
    ('porte-bois', 'Porte intérieure en bois', 'Lames horizontales, montants verticaux et poignée dorée.'),
    ('plan-hero', 'Plan de travail et décor de montagne', 'Un plan de travail en retour prolonge le cadre en bois du décor mural.'),
    ('chevet-bois', 'Chevet en bois avec prise intégrée', 'Le chevet occupe la largeur entre le lit et le mur, la prise en façade laisse le plateau libre.'),
    ('piece-de-vie', 'Pièce de vie rénovée', 'Sol clair, murs repris et ouverture vers la pièce voisine.'),
    ('habillage-fenetre', 'Chambre habillée de bois', 'Murs en lames de bois, fenêtre encadrée et soubassement.'),
]
# Point de cadrage (object-position, en %) : le sujet reste visible quel que soit le format de la case
FOCUS = {
    'verriere': (50, 22), 'chevet-bois': (50, 75), 'plan-bois-montagne': (50, 100), 'plan-travail': (70, 50), 'plan-hero': (72, 60), 'lames-bois': (50, 50),
    'habillage-fenetre': (45, 40), 'porte-bois': (50, 55), 'habillage-decor-alpin': (40, 50), 'piece-de-vie': (50, 55),
}

# ------------------------------------------------------------------ arguments (faits tenables uniquement)
ATOUTS = [
    ('user', 'Un interlocuteur unique', 'La même personne suit votre projet du premier échange à la réception.'),
    ('pin', 'En station comme en vallée', 'De Saint-Jean-de-Maurienne aux stations, toute la Maurienne.'),
    ('phone', 'Suivi à distance', 'Photos et points d’étape par WhatsApp si vous n’êtes pas sur place.'),
    ('ruler', 'Sur mesure', 'Chaque menuiserie est dessinée pour vos dimensions et vos usages.'),
]
REASSURANCE = ['Noté 4,9/5 sur Google', 'Devis gratuit, sans engagement', 'Suivi à distance', 'Toute la Maurienne']

# Avis Google réels (fiche « Batinova SAS », relevés le 17/12/2026 : 4,9/5, 12 avis).
# Sélection : pas d'avis signés du nom de famille de Hugo, un seul avis par famille.
GOOGLE_NOTE, GOOGLE_NB = '4,9', 12
GOOGLE_URL = 'https://maps.google.com/?cid=18244678549197966619'
AVIS = [
    ('François D.', 5, 'Super expérience avec Hugo, les travaux ont été réalisés parfaitement et dans les temps énoncés.'),
    ('Vanessa V.', 4, 'Belle réalisation, entreprise sérieuse, bon rapport qualité du travail / tarif, délais du chantier respectés.'),
    ('Christelle', 5, 'Très satisfaite du travail réalisé pour la rénovation de ma salle de bain. Entreprise très sérieuse. Je recommande.'),
    ('Pascal D.', 5, 'Prestations très satisfaisantes et réalisées conformément à nos souhaits, merci beaucoup.'),
    ('Julie M.', 5, 'Très beau faux plafond, merci pour tout. Entreprise sérieuse.'),
    ('Anne D.', 5, 'Super pose d’un parquet, très bon travail.'),
]

# Page architectes et professionnels
PRO_METIERS = ['Architecte', 'Architecte d’intérieur', 'Maître d’œuvre', 'Agence ou conciergerie', 'Syndic ou gestionnaire', 'Commerce ou hébergement', 'Promoteur ou investisseur', 'Autre']
PRO_CIBLES = [
    ('Architectes et architectes d’intérieur', 'Nous exécutons vos plans et vos détails de menuiserie, et vous alertons dès que le bâti réserve une surprise.'),
    ('Maîtres d’œuvre', 'Un lot menuiserie ou agencement, ou une rénovation complète coordonnée par un seul interlocuteur.'),
    ('Agences, conciergeries et gestionnaires', 'Rénovation et rafraîchissement des logements que vous gérez, organisés entre deux saisons.'),
    ('Commerces et hébergements', 'Agencement et habillage bois de vos espaces, avec des travaux planifiés selon votre saison.'),
]
PRO_ATOUTS = [
    ('Un interlocuteur unique', 'La même personne suit le chantier, du devis à la réception, et répond à vos questions.'),
    ('Des devis détaillés', 'Interventions, matériaux et prix poste par poste, pour vos propres chiffrages et vos clients.'),
    ('Un suivi en photos', 'Points d’étape par WhatsApp : vous suivez l’avancement sans monter sur le chantier.'),
    ('Des délais tenus', 'C’est ce que nos clients soulignent le plus souvent dans leurs avis Google.'),
]
PRO_FAQ = [
    ('Quels travaux pouvez-vous prendre en charge ?', 'Rénovation clé en main, menuiserie intérieure et extérieure, bardage extérieur, habillage bois intérieur et cuisines sur mesure.'),
    ('Intervenez-vous dans les stations ?', 'Oui, dans toute la Maurienne : Saint-Jean-de-Maurienne, Modane, La Toussuire, Le Corbier, Saint-Sorlin-d’Arves, Valloire et les autres communes de la vallée.'),
    ('Comment démarrer une collaboration ?', 'Présentez-vous avec le formulaire ou appelez-nous. Nous convenons d’un premier échange sur vos projets et votre façon de travailler.'),
    ('Pouvez-vous chiffrer à partir de plans ?', 'Oui. Envoyez vos plans, descriptifs ou photos : ils nous permettent de préparer un devis détaillé.'),
]

ETAPES = [
    ('Premier échange', 'Décrivez votre bien, son emplacement et vos envies, par téléphone, WhatsApp ou formulaire.'),
    ('Étude et devis', 'Nous précisons les interventions, les matériaux et le périmètre, puis vous recevez un devis détaillé.'),
    ('Réalisation', 'Nous organisons les travaux et faisons le point avec vous jusqu’à la réception.'),
]

FAQ_GENERALE = [
    ('Le devis est-il gratuit ?', 'Oui. Le devis est gratuit et sans engagement. Il détaille les interventions, les matériaux et le prix.'),
    ('Où intervenez-vous ?', 'Dans toute la Maurienne : Saint-Jean-de-Maurienne, Saint-Michel-de-Maurienne, Modane et les stations comme La Toussuire, Le Corbier, Saint-Sorlin-d’Arves ou Valloire.'),
    ('Je possède une résidence secondaire, faut-il être présent ?', 'Non. Un interlocuteur suit le chantier et vous tient informé en photos. Nous convenons ensemble des accès et des points d’étape.'),
    ('Travaillez-vous pour les professionnels et les investisseurs ?', 'Oui : particuliers, propriétaires de résidences secondaires, investisseurs en location saisonnière et locaux professionnels.'),
    ('Puis-je envoyer des photos de mon bien ?', 'Oui, depuis le formulaire ou par WhatsApp au ' + '07 43 33 23 23' + '. Les photos et les plans nous aident à préparer le devis.'),
]

# Choix du formulaire (clé, libellé)
FORM_PROJETS = [(s['k'], s['form']) for s in SERVICES] + [('autre', 'Autre projet')]
FORM_BIENS = ['Appartement', 'Chalet', 'Maison', 'Local professionnel']
