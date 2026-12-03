#!/usr/bin/env python3
"""Generateur du site statique Art'Cadres Luxembourg.
Produit des fichiers .html autonomes (header/footer partages) a cote de ce script.
Lancer :  python3 build.py
"""
import hashlib
import html
import json
import os
from datetime import date

OUT = os.path.dirname(os.path.abspath(__file__))


def _asset_ver(fname):
    """Hash court du fichier pour casser le cache navigateur a chaque changement."""
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), fname), "rb") as fh:
            return hashlib.md5(fh.read()).hexdigest()[:8]
    except OSError:
        return "1"


CSS_VER = _asset_ver("styles.css")
JS_VER = _asset_ver("script.js")
# Canonical = repo d'origine (Pages). Ne PAS mettre artcadres.lu tant que le
# WordPress y est encore live (sinon Google consoliderait vers l'ancien site).
# Au cutover DNS : SITE_URL = "https://artcadres.lu" + 301 (voir SEO/REDIRECTIONS-301.md).
SITE_URL = "https://guilllll.github.io/artcadres-preview"
# Google Analytics 4 (même propriété que l'ancien artcadres.lu). Chargé uniquement après « Accepter ».
GA4_ID = "G-TKPV3NNK46"
SOCIAL = [
    ("Facebook", "https://www.facebook.com/profile.php?id=100064057453207",
     '<path d="M14 8.5V6.8c0-.8.5-1 .9-1H17V2.2L14.1 2.2C10.9 2.2 10.2 4.6 10.2 6.1v2.4H8v3.6h2.2V22h3.8v-9.9h2.9l.4-3.6H14z"/>'),
    ("Instagram", "https://www.instagram.com/artcadres_luxembourg/",
     '<rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="4.2" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="17.4" cy="6.6" r="1.2"/>'),
    ("X (Twitter)", "https://twitter.com/ArtCadres",
     '<path d="M17.8 3h3.1l-6.8 7.8L22 21h-6.2l-4.9-6.4L5.3 21H2.2l7.3-8.3L2 3h6.4l4.4 5.8L17.8 3zm-1.1 16.2h1.7L7.4 4.7H5.6l11.1 14.5z"/>'),
    ("YouTube", "https://www.youtube.com/channel/UCtM0r48AFuU866f3fRU6mcA",
     '<path d="M21.6 7.2a2.5 2.5 0 0 0-1.8-1.8C18.2 5 12 5 12 5s-6.2 0-7.8.4A2.5 2.5 0 0 0 2.4 7.2C2 8.8 2 12 2 12s0 3.2.4 4.8a2.5 2.5 0 0 0 1.8 1.8C5.8 19 12 19 12 19s6.2 0 7.8-.4a2.5 2.5 0 0 0 1.8-1.8c.4-1.6.4-4.8.4-4.8s0-3.2-.4-4.8zM10 15V9l5.2 3L10 15z"/>'),
    ("Pinterest", "https://www.pinterest.fr/artcadreslux/",
     '<path d="M12.2 2C6.7 2 4 5.9 4 9.2c0 2 .8 3.7 2.4 4.4.3.1.5 0 .6-.3l.2-1c.1-.3 0-.4-.2-.7-.5-.6-.8-1.3-.8-2.4 0-3.1 2.3-5.8 6-5.8 3.3 0 5.1 2 5.1 4.7 0 3.5-1.6 6.5-3.9 6.5-1.3 0-2.2-1-1.9-2.3.4-1.5 1.1-3.2 1.1-4.3 0-1-.5-1.8-1.6-1.8-1.3 0-2.3 1.3-2.3 3.1 0 1.1.4 1.9.4 1.9l-1.5 6.5c-.4 1.9-.1 4.3 0 4.5 0 .1.2.2.3.1.1-.1 1.5-1.9 2-3.6l.8-3c.4.7 1.5 1.4 2.7 1.4 3.6 0 6-3.3 6-7.6C19.8 5.2 16.9 2 12.2 2z"/>'),
]
# Calendrier cal.com (voir section Réservation plus bas) : "compte/type-de-rdv", vide = carte d'attente.
CAL_LINK = os.environ.get("CAL_LINK", "")
DATE_PUBLISHED = "2026-09-01"
TEL_SCHEMA = "+352-27-84-94-88"
TEL_E164 = "+35227849488"

NAV = [
    ("Accueil", "index.html"),
    ("Restauration", "dorures-restauration.html"),
    ("Institutions", "institutions-entreprises.html"),
    ("Galerie", "notre-galerie.html"),
    ("Histoire", "notre-histoire.html"),
]
NAV_FRAME = [
    ("Encadrement sur mesure", "encadrement-sur-mesure.html"),
    ("Encadrement standard", "encadrement-standard.html"),
    ("Tirage photo", "tirage-photo.html"),
    ("Cimaises", "cimaises.html"),
]
NAV_CFG = ("Configurateur", "configurateur.html")
NAV_CTA = ("Contact", "contact.html")

ICON = {
    "frame": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="17" rx="1"/><rect x="7.5" y="7.5" width="9" height="9"/></svg>',
    "ruler": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3.5 20.5V3.5h5.5v11.5H20.5v5.5H3.5z"/><path d="M9 8H5.2M9 12H5.2M9 16H5.2M12 20.5v-3M16 20.5v-3"/></svg>',
    "photo": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="4" width="18" height="16" rx="1.5"/><circle cx="9" cy="11" r="1.8"/><path d="M21 16.2l-5.2-5.2-3.8 3.8-2.4-2.4-6.6 6.6"/></svg>',
    "bag": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 8h12l1.15 12.2H4.85L6 8z"/><path d="M9.2 8V6.3a2.8 2.8 0 0 1 5.6 0V8"/></svg>',
    "bars": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 7h14M5 12h14M5 17h14"/></svg>',
    "clock": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    "doc": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 3.5h8.5L20 8v12.5H7z"/><path d="M15.5 3.5V8H20M10 12.5h7M10 16.5h7"/></svg>',
    "size": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20V4M20 20H4M20 20V8M20 20h-6"/></svg>',
    "shield": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/></svg>',
}

ARROW = ('<span class="arw"><svg viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/>'
         '</svg></span>')


def e(s):
    return html.escape(s, quote=True)


def btn(label, href, cls="btn"):
    tgt = ' target="_blank" rel="noopener"' if href.startswith("http") else ""
    return f'<a class="{cls}" href="{href}"{tgt}>{e(label)} {ARROW}</a>'


def btn_orange(label, href):
    """CTA orange — Contact / rendez-vous, plus exception devis configurateur."""
    return btn(label, href, cls="btn")


def btn_plain(label, href, arrow=True):
    """Lien discret (configurateur, liens secondaires)."""
    tgt = ' target="_blank" rel="noopener"' if href.startswith("http") else ""
    arw = f" {ARROW}" if arrow else ""
    return f'<a class="btn2" href="{href}"{tgt}>{e(label)}{arw}</a>'


def header(active):
    frame_on = active in {href for _, href in NAV_FRAME}
    links = ""
    for label, href in NAV:
        if label == "Accueil":
            cur = ' aria-current="page"' if href == active else ""
            links += f'<a href="{href}"{cur}><span>{e(label)}</span></a>'
            cur_f = ' aria-current="page"' if frame_on else ""
            parts = []
            for lab, h in NAV_FRAME:
                ac = ' aria-current="page"' if h == active else ""
                parts.append(f'<a href="{h}"{ac}>{e(lab)}</a>')
            items = "".join(parts)
            links += (
                f'<div class="nav-dd">'
                f'<button type="button" class="nav-dd__btn"{cur_f} aria-expanded="false" aria-haspopup="true">'
                f'<span>Services</span></button>'
                f'<div class="nav-dd__menu">{items}</div></div>'
            )
            cur_cfg = ' aria-current="page"' if NAV_CFG[1] == active else ""
            links += f'<a href="{NAV_CFG[1]}"{cur_cfg}><span>{e(NAV_CFG[0])}</span></a>'
            continue
        cur = ' aria-current="page"' if href == active else ""
        links += f'<a href="{href}"{cur}><span>{e(label)}</span></a>'
    cur = ' aria-current="page"' if NAV_CTA[1] == active else ""
    links += f'<a class="cta" href="{NAV_CTA[1]}"{cur}><span>{e(NAV_CTA[0])}</span></a>'
    return f'''<div class="announce"><a href="contact.html#rdv">Votre artisan encadreur vous accueille avec ou sans rendez-vous.</a></div>
<header class="site-header">
  <div class="bar">
    <a class="logo" href="index.html"><img src="assets/logo-artcadres-fonce.svg" alt="Art'Cadres Luxembourg"></a>
    <button type="button" class="nav-toggle" aria-label="Ouvrir le menu" aria-expanded="false" aria-controls="site-nav" onclick="document.body.classList.toggle('nav-open')">
      <svg viewBox="0 0 24 24"><path d="M3 6h18M3 12h18M3 18h18"/></svg>
    </button>
    <nav class="nav" id="site-nav" aria-hidden="true">
      <button type="button" class="nav-toggle nav-close" aria-label="Fermer le menu" onclick="document.body.classList.remove('nav-open')">
        <svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg>
      </button>
      {links}
    </nav>
    <div class="nav-backdrop" onclick="document.body.classList.remove('nav-open')"></div>
  </div>
</header>'''


def footer():
    trust = [
        ("shield", "Un savoir-faire depuis 1972", "L'encadrement d'art de Kathia Neumann, à Luxembourg.", "notre-histoire.html"),
        ("size", "Grands formats & institutions", "Panneaux monumentaux · pose sur site.", "institutions-entreprises.html"),
        ("photo", "Restauration de tableaux", "Tableaux, cadres et patrimoine familial.", "dorures-restauration.html"),
        ("doc", "Devis en ligne Nielsen", "Configurateur · retrait selon les stocks disponibles.", "configurateur.html"),
    ]
    trust_html = "".join(
        f'<a class="trust__item trust__link" href="{href}"><div class="trust__ico">{ICON[k]}</div>'
        f'<h4>{t}</h4><p>{d}</p></a>' for k, t, d, href in trust)
    return f'''<section class="trust trust--icons"><div class="trust__grid">{trust_html}</div></section>
<footer class="site-footer"><div class="fw">
  <div class="footer-cols">
    <div class="fcol footer-logo">
      <img src="assets/logo-artcadres-blanc.svg" alt="Art'Cadres Luxembourg">
      <p>Encadrement sur mesure, cadres standards, dorure et restauration de tableaux. 2 bis rue de la toison d'or, L-2342 Luxembourg (Hollerich). Parking à 50 m. Conseil et installation à domicile, pose sur site dans un rayon de 25 km.</p>
    </div>
    <div class="fcol"><h3>Nos prestations</h3><div class="flinks">
      <a href="encadrement-sur-mesure.html">Encadrement sur mesure</a>
      <a href="encadrement-standard.html">Cadres standards</a>
      <a href="dorures-restauration.html">Dorure &amp; restauration</a>
      <a href="tirage-photo.html">Tirage photo</a>
      <a href="cimaises.html">Cimaises</a>
      <a href="configurateur.html">Composer votre cadre</a>
    </div></div>
    <div class="fcol"><h3>Explorer</h3><div class="flinks">
      <a href="index.html">Accueil</a>
      <a href="notre-histoire.html">Notre histoire</a>
      <a href="notre-galerie.html">Notre galerie</a>
      <a href="institutions-entreprises.html">Institutions &amp; entreprises</a>
      <a href="encadrement-grand-format.html">Grands formats</a>
      <a href="glossaire-encadrement.html">Glossaire</a>
      <a href="contact.html">Contact</a>
    </div></div>
    <div class="fcol"><h3>Nous contacter</h3>
      <p>Une œuvre à encadrer, restaurer, ou une question ? <a href="contact.html">Écrivez-nous</a>.</p>
      <p><a class="fbook" href="contact.html#rdv">Prendre rendez-vous</a></p>
      <p><a href="mailto:contact@artcadres.lu">contact@artcadres.lu</a><br>
      <a href="tel:+35227849488">+352 27 84 94 88</a><br>
      2 bis rue de la toison d'or, L-2342 Luxembourg</p>
      <div class="fsocial">{"".join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="{e(n)}"><svg viewBox="0 0 24 24" aria-hidden="true">{p}</svg></a>' for n, u, p in SOCIAL)}</div>
    </div>
  </div>
  <div class="footer-legal">
    <a href="mentions-legales.html">Mentions légales</a>
    <a href="conditions-generales-de-vente.html">CGV</a>
    <a href="politique-de-confidentialite.html">Confidentialité</a>
    <a href="politique-des-cookies.html">Cookies</a>
    <button type="button" class="footer-legal__btn" data-consent-reset>Gérer les cookies</button>
  </div>
  <div class="footer-bottom">© 2026 Art'Cadres Luxembourg · Un savoir-faire d'encadrement depuis 1972.</div>
</div></footer>'''


def schema_local():
    data = {
        "@context": "https://schema.org",
        "@type": ["ProfessionalService", "LocalBusiness"],
        "@id": SITE_URL + "/#localbusiness",
        "name": "Art'Cadres Luxembourg",
        "alternateName": "Art'Cadres Encadrement",
        "description": "Encadreur d'art à Luxembourg : sur mesure, cadres Nielsen, dorure, restauration de tableaux et galerie. Un savoir-faire depuis 1972.",
        "url": SITE_URL + "/",
        "image": SITE_URL + "/assets/boutique-kathia.jpg",
        "telephone": TEL_SCHEMA,
        "email": "contact@artcadres.lu",
        "foundingDate": "1972",
        "priceRange": "€€€",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "2 bis rue de la toison d'or",
            "addressLocality": "Luxembourg",
            "addressRegion": "Luxembourg",
            "postalCode": "L-2342",
            "addressCountry": "LU",
        },
        "geo": {"@type": "GeoCoordinates", "latitude": 49.5974, "longitude": 6.1183},
        "hasMap": "https://www.google.com/maps?cid=961735473174028194",
        "openingHoursSpecification": [{
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Wednesday", "Thursday", "Friday", "Saturday"],
            "opens": "10:00",
            "closes": "18:00",
        }],
        "areaServed": [
            {"@type": "City", "name": "Luxembourg"},
            {"@type": "Place", "name": "Hollerich"},
            {"@type": "Place", "name": "Howald"},
            {"@type": "AdministrativeArea", "name": "Grande Région"},
        ],
        "founder": {"@id": SITE_URL + "/#kathia"},
        "employee": [
            {"@id": SITE_URL + "/#kathia"},
        ],
        "makesOffer": [
            {"@type": "Offer", "itemOffered": {
                "@type": "Service", "@id": SITE_URL + "/encadrement-sur-mesure.html#service",
                "name": "Encadrement sur mesure",
                "url": SITE_URL + "/encadrement-sur-mesure.html",
            }},
            {"@type": "Offer", "itemOffered": {
                "@type": "Service", "@id": SITE_URL + "/encadrement-standard.html#service",
                "name": "Cadres Nielsen",
                "url": SITE_URL + "/encadrement-standard.html",
            }},
            {"@type": "Offer", "itemOffered": {
                "@type": "Service", "@id": SITE_URL + "/dorures-restauration.html#service",
                "name": "Restauration de tableaux et dorure",
                "url": SITE_URL + "/dorures-restauration.html",
            }},
            {"@type": "Offer", "itemOffered": {
                "@type": "Service", "@id": SITE_URL + "/institutions-entreprises.html#service",
                "name": "Encadrement institutions et entreprises",
                "url": SITE_URL + "/institutions-entreprises.html",
            }},
        ],
        "knowsAbout": [
            "Encadrement d'art", "Restauration de tableaux", "Dorure à la feuille",
            "Cadres Nielsen", "Pose grand format",
        ],
    }
    people = [
        {
            "@context": "https://schema.org",
            "@type": "Person",
            "@id": SITE_URL + "/#kathia",
            "name": "Kathia Neumann",
            "jobTitle": "Fondatrice, encadreur d'art",
            "worksFor": {"@id": SITE_URL + "/#localbusiness"},
            "image": SITE_URL + "/assets/kathia-portrait.jpg",
            "url": SITE_URL + "/notre-histoire.html",
        },
    ]
    tags = [f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>']
    for p in people:
        tags.append(f'<script type="application/ld+json">{json.dumps(p, ensure_ascii=False)}</script>')
    tags.append(schema_organization())
    tags.append(schema_website())
    return "\n  ".join(tags)


def schema_organization():
    data = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "@id": SITE_URL + "/#organization",
        "name": "Art'Cadres Luxembourg",
        "alternateName": "Art'Cadres Encadrement",
        "url": SITE_URL + "/",
        "logo": SITE_URL + "/assets/logo-artcadres-fonce.svg",
        "sameAs": [u for _, u, _ in SOCIAL],
    }
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>'


def schema_website():
    data = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "@id": SITE_URL + "/#website",
        "url": SITE_URL + "/",
        "name": "Art'Cadres Luxembourg",
        "inLanguage": "fr-LU",
        "publisher": {"@id": SITE_URL + "/#organization"},
    }
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>'


def provider_entity():
    return {
        "@id": SITE_URL + "/#localbusiness",
        "@type": "LocalBusiness",
        "name": "Art'Cadres Luxembourg",
        "url": SITE_URL + "/",
        "telephone": TEL_SCHEMA,
    }


def schema_contact_page():
    data = {
        "@context": "https://schema.org",
        "@type": "ContactPage",
        "name": "Contact Art'Cadres Luxembourg",
        "url": SITE_URL + "/contact.html",
        "mainEntity": {"@id": SITE_URL + "/#localbusiness"},
    }
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>'


def schema_institutions_page():
    data = {
        "@context": "https://schema.org",
        "@type": "WebPage",
        "name": "Encadrement entreprises et institutions au Luxembourg",
        "url": SITE_URL + "/institutions-entreprises.html",
        "description": "Références B2B : Deloitte, Accor, SES, Bibliothèque nationale du Luxembourg.",
        "about": {"@id": SITE_URL + "/#localbusiness"},
    }
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>'


def schema_faq(items):
    data = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in items
        ],
    }
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>'


CRUMBS = {
    "index.html": [("Accueil", "index.html")],
    "encadrement-sur-mesure.html": [("Accueil", "index.html"), ("Sur mesure", "encadrement-sur-mesure.html")],
    "encadrement-standard.html": [("Accueil", "index.html"), ("Standards", "encadrement-standard.html")],
    "dorures-restauration.html": [("Accueil", "index.html"), ("Restauration", "dorures-restauration.html")],
    "institutions-entreprises.html": [("Accueil", "index.html"), ("Institutions", "institutions-entreprises.html")],
    "notre-galerie.html": [("Accueil", "index.html"), ("Galerie", "notre-galerie.html")],
    "notre-histoire.html": [("Accueil", "index.html"), ("Histoire", "notre-histoire.html")],
    "configurateur.html": [("Accueil", "index.html"), ("Configurateur", "configurateur.html")],
    "contact.html": [("Accueil", "index.html"), ("Contact", "contact.html")],
    "encadrement-grand-format.html": [("Accueil", "index.html"), ("Grands formats", "encadrement-grand-format.html")],
    "glossaire-encadrement.html": [("Accueil", "index.html"), ("Glossaire", "glossaire-encadrement.html")],
    "tirage-photo.html": [("Accueil", "index.html"), ("Tirage photo", "tirage-photo.html")],
    "cimaises.html": [("Accueil", "index.html"), ("Cimaises", "cimaises.html")],
    "404.html": [("Accueil", "index.html"), ("Page introuvable", "404.html")],
}


def schema_breadcrumb(active):
    trail = CRUMBS.get(active) or CRUMBS["index.html"]
    items = []
    for i, (name, href) in enumerate(trail, 1):
        loc = SITE_URL + ("/" if href == "index.html" else "/" + href)
        items.append({"@type": "ListItem", "position": i, "name": name, "item": loc})
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>'


def schema_service(name, desc, page_file):
    data = {
        "@context": "https://schema.org",
        "@type": "Service",
        "@id": SITE_URL + "/" + page_file + "#service",
        "name": name,
        "description": desc,
        "url": SITE_URL + "/" + page_file,
        "provider": provider_entity(),
        "areaServed": [
            {"@type": "City", "name": "Luxembourg"},
            {"@type": "Place", "name": "Hollerich"},
            {"@type": "Place", "name": "Howald"},
        ],
    }
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>'


def schema_images(items):
    """items = (contentUrl_path, name)."""
    data = {
        "@context": "https://schema.org",
        "@type": "ImageGallery",
        "name": "Galerie Art'Cadres Luxembourg",
        "url": SITE_URL + "/notre-galerie.html",
        "image": [
            {
                "@type": "ImageObject",
                "contentUrl": SITE_URL + "/" + src,
                "name": name,
                "creator": {"@id": SITE_URL + "/#organization"},
                "copyrightHolder": {"@id": SITE_URL + "/#organization"},
            }
            for src, name in items
        ],
    }
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>'


def faq_markup(items):
    return "".join(
        f'<details class="faq-item"><summary>{e(q)}</summary>'
        f'<div class="faq-a"><div class="faq-a__in"><p>{e(a)}</p></div></div></details>'
        for q, a in items
    )


def compare_table(caption, headers, rows):
    th = "".join(f"<th>{e(h)}</th>" for h in headers)
    trs = ""
    for row in rows:
        cells = ""
        for i, c in enumerate(row):
            if i == 0:
                cells += f'<th scope="row" class="p-table__crit">{e(c)}</th>'
            else:
                cells += f'<td data-col="{e(headers[i])}">{e(c)}</td>'
        trs += f"<tr>{cells}</tr>"
    cap = f'<h2 class="p-table-title reveal">{e(caption)}</h2>' if caption else ""
    return (
        f'{cap}<div class="p-table-wrap reveal">'
        f'<table class="p-table p-table--compare"><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'
    )


def faq_section(title, items):
    return (
        f'<div class="p-faq-block reveal"><h2 class="p-h2">{e(title)}</h2>'
        f'<div class="faq">{faq_markup(items)}</div></div>'
    )


def crumbs_nav(active):
    trail = CRUMBS.get(active)
    if not trail or len(trail) < 2:
        return ""
    parts = []
    for i, (label, href) in enumerate(trail):
        if i == len(trail) - 1:
            parts.append(f'<span aria-current="page">{e(label)}</span>')
        else:
            parts.append(f'<a href="{href}">{e(label)}</a>')
    sep = '<span class="crumbs__sep" aria-hidden="true">/</span>'
    return f'<nav class="crumbs" aria-label="Fil d\'Ariane">{sep.join(parts)}</nav>'


import re as _re
_SCRIPT = _re.compile(r"(<script\b.*?</script>|<style\b.*?</style>)", _re.S)
_TAGTXT = _re.compile(r">([^<]+)<")


def _fr_text(t):
    t = _re.sub(r"(?<=\S) ([?!;])", "\u202f\\1", t)
    t = _re.sub(r"(?<=\S) :(?=\s|$)", "\u00a0:", t)
    t = t.replace("« ", "«\u00a0").replace(" »", "\u00a0»")
    return t


def fr_typo(doc):
    parts = _SCRIPT.split(doc)
    for i in range(0, len(parts), 2):
        parts[i] = _TAGTXT.sub(lambda m: ">" + _fr_text(m.group(1)) + "<", parts[i])
    return "".join(parts)


def page(title, description, body, active, extra_head="", og_image=None, json_ld="", body_class="", noindex=False):
    slug = "" if active == "index.html" else active
    canonical = SITE_URL + ("/" if not slug else "/" + slug)
    og_img = og_image or (SITE_URL + "/assets/og-default.jpg")
    head_extra = f"\n  {extra_head}" if extra_head else ""
    if json_ld:
        head_extra += f"\n  {json_ld}"
    if active in CRUMBS:
        head_extra += f"\n  {schema_breadcrumb(active)}"
    crumb_html = crumbs_nav(active)
    return fr_typo(f'''<!DOCTYPE html>
<html lang="fr-LU">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)}</title>
  <meta name="description" content="{e(description)}">
  <meta name="robots" content="{'noindex, nofollow' if (noindex or 'github.io' in SITE_URL) else 'index, follow'}">
  <meta name="theme-color" content="#191919">
  <link rel="icon" href="favicon.ico" sizes="any">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="apple-touch-icon.png">
  <meta property="article:published_time" content="{DATE_PUBLISHED}">
  <meta property="article:modified_time" content="{date.today().isoformat()}">
  <link rel="canonical" href="{canonical}">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="fr_LU">
  <meta property="og:site_name" content="Art'Cadres Luxembourg">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(description)}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{og_img}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{e(title)}">
  <meta name="twitter:description" content="{e(description)}">
  <meta name="twitter:image" content="{og_img}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="styles.css?v={CSS_VER}">{head_extra}
</head>
<body{f' class="{body_class}"' if body_class else ''}>
{header(active)}
{crumb_html}
<main>
{body}
</main>
{footer()}
<div class="ck" data-ga="{GA4_ID}" role="dialog" aria-live="polite" aria-label="Cookies" hidden>
  <p class="ck__txt">Nous utilisons des cookies pour afficher la carte Google Maps{' et le calendrier de réservation' if CAL_LINK else ''}, et pour mesurer l'audience du site (Google Analytics). <a href="politique-des-cookies.html">En savoir plus</a></p>
  <div class="ck__btns"><button type="button" class="btn2 ck__no" data-consent-refuse>Refuser</button><button type="button" class="btn ck__yes" data-consent-accept>Accepter</button></div>
</div>
<script defer src="script.js?v={JS_VER}"></script>
</body>
</html>''')


# ---------- Fragments reutilisables ----------
def content_list(title, items, spaced=False):
    lis = "".join(f'<li><span class="t">{e(t)}</span><span class="d">{e(d)}</span></li>'
                  for t, d in items)
    h = f'<h3 class="p-listh">{e(title)}</h3>' if title else ""
    if spaced:
        return f'<div class="p-list-block reveal">{h}<ul>{lis}</ul></div>'
    return f'{h}<ul>{lis}</ul>'


def metier_grid(title, items):
    """Mosaïque atelier : 2 tuiles larges + compactes. items = (img, title, line, href, featured).
    featured True = --lg, 'band' = bandeau pleine largeur (tirage photo)."""
    cells = ""
    for img, t, d, href, featured in items:
        extra = ""
        if featured is True:
            extra = " metier__item--lg"
        elif featured == "band":
            extra = " metier__item--band"
        cells += (
            f'<a class="metier__item{extra}" href="{href}">'
            f'<div class="p-frame"><img src="{img}" alt="{e(t)}" loading="lazy"></div>'
            f'<h3>{e(t)}</h3><p>{e(d)}</p></a>'
        )
    return (
        f'<div class="metier reveal">'
        f'<h2 class="metier__h">{e(title)}</h2>'
        f'<div class="metier__grid">{cells}</div></div>'
    )


def strip(imgs, cols, captions=None, large=False):
    cells = ""
    for i, s in enumerate(imgs):
        load = "eager" if i == 0 else "lazy"
        cap = ""
        alt = ""
        if captions and i < len(captions):
            alt = captions[i]
            cap = f'<figcaption class="p-cap p-cap--lg">{e(captions[i])}</figcaption>'
        lg = " p-scell--lg" if large else ""
        cells += (f'<figure class="p-scell{lg}"><div class="p-frame"><img src="{s}" alt="{e(alt)}" '
                  f'width="800" height="1000" loading="{load}"></div>{cap}</figure>')
    lg_cls = " p-strip--lg" if large else ""
    return f'<div class="p-strip strip-{cols}{lg_cls} reveal">{cells}</div>'


def rest_gallery():
    """Avant / pendant / après en grand, puis un second tableau avant-après."""
    steps = [
        ("assets/rest-avant.jpg", "Avant", "Vernis jauni, toile percée, couleurs ensevelies."),
        ("assets/rest-pendant.jpg", "Pendant", "Consolidation et tests de nettoyage à l'atelier."),
        ("assets/rest-apres.jpg", "Après", "Éclat retrouvé, cadre doré à la feuille."),
    ]
    cells = "".join(
        f'<figure class="rest-step"><div class="p-frame">'
        f'<img src="{src}" alt="{e(title + " - " + cap)}" width="900" height="1125" loading="lazy"></div>'
        f'<figcaption class="p-cap p-cap--lg"><strong>{e(title)}</strong> · {e(cap)}</figcaption>'
        f'</figure>'
        for src, title, cap in steps)
    pair = (
        '<div class="rest-ba">'
        '<figure class="rest-step"><div class="p-frame">'
        '<img src="assets/ac-dorures-3.jpg" alt="Tableau de 1912 avant restauration, pertes de matière" loading="lazy">'
        '</div><figcaption class="p-cap p-cap--lg"><strong>Avant</strong> · Écaillage et pertes de matière</figcaption></figure>'
        '<figure class="rest-step"><div class="p-frame">'
        '<img src="assets/ac-dorures-4.jpg" alt="Tableau de 1912 après restauration à l\'atelier" loading="lazy">'
        '</div><figcaption class="p-cap p-cap--lg"><strong>Après</strong> · Remise en valeur du tableau</figcaption></figure>'
        '</div>'
    )
    return (
        '<div class="rest-work rest-work--lead reveal">'
        '<h2 class="p-h2">Avant, pendant, après</h2>'
        f'<div class="rest-steps">{cells}</div>'
        f'{pair}'
        '</div>'
    )


def client_restoration_gallery():
    """Photos et vidéo reçues pour illustrer une intervention de restauration."""
    items = [
        ("assets/rest-client-01.jpg", "Vue du revers : châssis et reprises de conservation."),
        ("assets/rest-client-02.jpg", "Détail d'une toile déchirée avant intervention."),
        ("assets/rest-client-03.jpg", "Peinture ancienne : déchirures, lacunes et soulèvements."),
        ("assets/rest-client-04.jpg", "Détail du revers et des renforts de la toile."),
    ]
    cells = "".join(
        f'<figure class="rest-client-card reveal"><div class="p-frame">'
        f'<img src="{src}" alt="{e(cap)}" loading="lazy"></div>'
        f'<figcaption class="p-cap p-cap--lg">{e(cap)}</figcaption></figure>'
        for src, cap in items)
    return (
        '<section class="rest-client-gallery" aria-labelledby="rest-client-title">'
        '<span class="p-eyebrow">Étude de cas</span>'
        '<h2 id="rest-client-title" class="p-h2">Une restauration, en détail</h2>'
        '<p class="p-sub">Quelques vues d’une intervention : déchirures, pertes de matière, revers de la toile et gestes de consolidation.</p>'
        f'<div class="rest-client-grid">{cells}</div>'
        '<figure class="rest-client-video reveal"><div class="p-frame">'
        '<video controls playsinline preload="metadata" poster="assets/rest-client-03.jpg" aria-label="Vidéo d’une intervention de restauration sur une toile">'
        '<source src="assets/rest-client-video.mp4" type="video/mp4">'
        '</video></div><figcaption class="p-cap p-cap--lg">Vidéo d’une intervention de restauration sur une toile.</figcaption></figure>'
        '</section>'
    )


def content_hero(eyebrow, heading, lead_html, image, caption, solo=False, eager_img=False, wide=False):
    if solo:
        fig = ""
    else:
        cap = f'<figcaption class="p-cap p-cap--lg">{e(caption)}</figcaption>' if caption else ""
        load = "eager" if eager_img else "lazy"
        fig = (f'<figure class="reveal" style="--d:120ms"><div class="p-frame">'
               f'<img src="{image}" alt="{e(heading)}" width="1200" height="900" loading="{load}"></div>{cap}</figure>')
    solo_cls = " p-hero-solo" if solo else ""
    wide_cls = " p-hero--wide" if wide else ""
    return (f'<div class="p-hero{solo_cls}{wide_cls}"><div class="p-intro reveal">'
            f'<span class="p-eyebrow">{e(eyebrow)}</span>'
            f'<h1 class="p-h1">{e(heading)}</h1>'
            f'<div class="p-lead">{lead_html}</div></div>{fig}</div>')


def content_story(title, paras):
    body = "".join(f"<p>{p}</p>" for p in paras)
    return (f'<div class="p-story reveal"><h2>{e(title)}</h2>'
            f'<div class="p-body">{body}</div></div>')


def logo_wall(items, flex=False):
    tiles = "".join(
        f'<div class="logotile"><div class="logomark">{e(m)}</div>'
        f'<span class="lname">{e(n)}</span>'
        + (f'<span class="lsub">{e(s)}</span>' if s else "")
        + "</div>" for m, n, s in items)
    cls = "logowall flex reveal" if flex else "logowall cols-4 reveal"
    return f'<div class="{cls}">{tiles}</div>'


def legal_page(slug, title, description, html_file):
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "contenu", html_file)
    with open(root, encoding="utf-8") as f:
        body_html = f.read()
    body = f'''<section class="section legal"><div class="p-w">
<span class="p-eyebrow">Informations</span>
<h1 class="p-h1">{e(title)}</h1>
<div class="legal__body">{body_html}</div>
</div></section>'''
    return (slug, f"{title} | Art'Cadres Luxembourg", description, body)


def ref_logo_strip(items):
    """Bande logos clients. items = ('img', fichier, alt, classe) ou ('word', variante, alt, html)."""
    tiles = []
    for item in items:
        kind = item[0]
        if kind == "img":
            _, fname, alt, cls = item
            tiles.append(
                f'<div class="logotile logotile--brand"><img class="logosvg {cls}" '
                f'src="assets/logos/{fname}" alt="{e(alt)}" loading="lazy"></div>'
            )
        else:
            _, variant, alt, html_inner = item
            tiles.append(
                f'<div class="logotile logotile--brand">'
                f'<span class="logoword logoword--{variant}">{html_inner}</span></div>'
            )
    return f'<div class="logostrip reveal-in">{"".join(tiles)}</div>'


def ref_vignettes(items):
    """Vignettes photo sous le bandeau logos. items = (img, alt, caption)."""
    cells = "".join(
        f'<figure class="ref-showcase__cell"><div class="ref-showcase__frame"><img src="{img}" '
        f'alt="{e(alt)}" loading="lazy"></div>'
        f'<figcaption class="p-cap p-cap--lg"><strong>{e(alt)}</strong> · {e(cap)}</figcaption></figure>'
        for img, alt, cap in items)
    return f'<div class="ref-showcase reveal-in">{cells}</div>'


def polaroid_stack(items):
    """Pile de polaroids 4:5 qui se chevauchent (hero)."""
    figs = []
    for i, (src, alt) in enumerate(items):
        load = "eager" if i == 0 else "lazy"
        figs.append(
            f'<figure class="polaroid" data-home="{i}" data-slot="{i}"><img src="{src}" alt="{e(alt)}" '
            f'width="640" height="800" loading="{load}" draggable="false"></figure>'
        )
    return f'<div class="polaroids">{"".join(figs)}</div>'


def logo_block(items, label="Ils nous font confiance"):
    return (f'<div class="logo-block">'
            f'<p class="logo-block__lab">{e(label)}</p>'
            f'{ref_logo_strip(items)}</div>')


def tech_cards(items):
    cards = "".join(
        f'<article class="tech-card reveal"><figure class="tech-card__img">'
        f'<img src="{img}" alt="{e(title)}" loading="lazy"></figure>'
        f'<h3>{e(title)}</h3><p>{e(txt)}</p></article>'
        for img, title, txt in items)
    return f'<div class="tech-grid">{cards}</div>'


def icon_row(items, extra=""):
    """Ligne d'icônes + texte court (pages services)."""
    cells = "".join(
        f'<div class="p-ico"><div class="p-ico__mark">{ICON[ic]}</div>'
        f'<h3>{e(t)}</h3><p>{e(d)}</p></div>' for ic, t, d in items)
    cls = f"p-icos{extra} reveal"
    return f'<div class="{cls}">{cells}</div>'


def matters_block():
    return (
        '<h2 class="p-h2 reveal">Les trois choix qui font un cadre</h2>'
        '<div class="matters reveal">'
        "<article><h3>Le passe-partout</h3>"
        "<p>Le carton biseauté placé entre l'œuvre et le verre. Il empêche le papier de toucher le verre et il donne de l'air au sujet. Contrecollé pH neutre, sans acide.</p></article>"
        "<article><h3>Le verre</h3>"
        "<p>Il protège l'œuvre, et on la regarde à travers. Selon la pièce, on cherche moins de reflets, plus de filtrage UV, ou les deux. Le détail figure dans le tableau ci-dessous.</p></article>"
        "<article><h3>La baguette</h3>"
        "<p>Le cadre lui-même. Moulures Nielsen ou bois, choisies à l'atelier devant les échantillons, pour le sujet comme pour le mur où il sera accroché.</p></article>"
        "</div>"
    )


def client_cards(items):
    cards = "".join(
        f'<article class="inst-card reveal"><figure class="inst-card__img"><img src="{img}" '
        f'alt="{e(name)}" loading="lazy"></figure>'
        f'<div class="inst-card__body"><h3>{e(name)}</h3><p class="inst-card__tag">{e(tag)}</p>'
        f'<p>{e(txt)}</p></div></article>'
        for img, name, tag, txt in items)
    return f'<div class="inst-grid">{cards}</div>'


# ================= ACCUEIL =================
services = [
    ("frame", "01", "Cadres standards",
     "Aluminium anodisé ou bois Nielsen, prêts à l'emploi. Une sélection permanente à la boutique, à composer aussi en ligne et à retirer selon les stocks disponibles à la boutique.",
     "encadrement-standard.html"),
    ("ruler", "02", "Cadres sur mesure",
     "Chaque œuvre dicte sa baguette, son passe-partout et son verre. Nous étudions le format, la lumière et le lieu, puis nous réalisons le cadre à l'atelier.",
     "encadrement-sur-mesure.html"),
    ("photo", "03", "Dorure & restauration",
     "Tableaux, dorure à la feuille et patrimoine familial. Diagnostic en boutique et interventions mesurées et réversibles, pour rendre à la pièce sa présence.",
     "dorures-restauration.html"),
    ("bag", "04", "Institutions & entreprises",
     "Collections d'entreprise, hôtellerie et institutions. Grands formats, séries et pose sur site, du Luxembourg à la Grande Région.",
     "institutions-entreprises.html"),
]
svc_html = "".join(
    f'<a class="p-svc" href="{href}"><div class="p-svc__head">'
    f'<div class="p-svc__ico">{ICON[ic]}</div><span class="n">{n}</span></div>'
    f'<h3>{e(t)}</h3><p>{e(d)}</p></a>'
    for ic, n, t, d, href in services)

REF_LOGOS = [
    ("img", "logo-ref-deloitte.svg", "Deloitte", "logosvg--deloitte"),
    ("img", "logo-ref-accor.svg", "Accor", "logosvg--accor"),
    ("img", "logo-ref-ses.svg", "SES", "logosvg--ses"),
    ("word", "bnl", "Bibliothèque nationale du Luxembourg", "BnL"),
    ("word", "heler", "Maison Heler", "Maison Heler"),
    ("word", "mchat", "M.Chat", "M.CHAT"),
]
conf_hl = [
    ("ref-deloitte-install", "Deloitte Luxembourg", "Panneaux muraux et œuvres pour les bureaux"),
    ("ref-accor", "Accor · ibis Styles & Mercure", "Encadrements pour l'hôtellerie"),
    ("ref-maisonheler", "Maison Heler, Metz", "Le bar de l'hôtel signé Philippe Starck"),
    ("ref-mchat", "M.Chat", "Collaboration avec l'artiste Thoma Vuille"),
]
conf_hl_html = "".join(
    f'<figure class="p-scell"><div class="p-frame"><img src="assets/{s}.jpg" '
    f'alt="{e(n)}" loading="lazy"></div><figcaption class="p-cap p-cap--lg">'
    f'<strong>{e(n)}</strong> · {e(d)}.</figcaption></figure>' for s, n, d in conf_hl)

REF_VIGNETTES = [
    ("assets/ref-deloitte-hall.jpg", "Deloitte", "Grand format installé sur site"),
    ("assets/biblio-kathia.jpg", "Bibliothèque nationale du Luxembourg", "Grand format in situ"),
    ("assets/ent-reunion.jpg", "Bureaux d'entreprise", "Photographies encadrées en salle de réunion"),
    ("assets/ref-accor-hotel.jpg", "Accor", "Mur d'œuvres encadrées, hôtel Mercure"),
]

GAL_TEASER = [
    ("assets/gal-01.jpg", "Illustration contemporaine, cadre vert"), ("assets/gal-04.jpg", "Inspiration aquarelle"),
    ("assets/gal-06.jpg", "Aquarelle, cadre rose et passe-partout"), ("assets/gal-07.jpg", "Lithographie, cadre noir et passe-partout"),
    ("assets/gal-13.jpg", "Série photographique en grille"), ("assets/gal-14.jpg", "Portrait, cadre doré à l'ancienne"),
    ("assets/gal-18.jpg", "Paysage, cadre baroque"), ("assets/gal-21.jpg", "Photographie ancienne, cadre ovale doré"),
    ("assets/gal-15.jpg", "Tirage photo et encadrement passe-partout avec verre True Color protection UV"),
]
gal_teaser_html = "".join(
    f'<a class="gal-teaser__cell" href="notre-galerie.html#realisations"><span class="gal-teaser__img"><img src="{img}" alt="{e(cap)}" loading="lazy"></span><span class="gal-teaser__cap">{e(cap)}</span></a>'
    for img, cap in GAL_TEASER)

FAQ_HOME = [
    ("Combien coûte un encadrement sur mesure ?",
     "Le prix d'un encadrement sur mesure au Luxembourg dépend du format, de la baguette, du passe-partout et du verre. Pour les cadres Nielsen courants, notre configurateur calcule le tarif en direct : vous voyez le montant avant de vous déplacer à Hollerich. Un montage muséal, une Marie-Louise biseautée, une caisse américaine, un objet en volume ou un verre anti-UV à 99 % sortent du catalogue : nous établissons alors un devis à la boutique, sans engagement. Les grands formats et les séries d'entreprise suivent un chiffrage à part, avec pose sur site si besoin. Apportez l'œuvre ou les cotes : nous vous indiquons une fourchette dès le premier rendez-vous."),
    ("Quel est le délai ?",
     "Un cadre standard Nielsen se retire souvent en Click & Collect, selon les stocks disponibles à la boutique. Un encadrement sur mesure prend en général quelques jours : le temps de commander la baguette, de couper les cartons et de monter le verre. Les montages muséaux, les objets et les très grands formats demandent davantage de préparation. Une restauration de tableau suit un planning propre, convenu après diagnostic, car le séchage des vernis et des apprêts ne se précipite pas. Pour une commande institutionnelle (portraits officiels, série d'hôtel, panneaux Deloitte), nous verrouillons les dates de pose avec vous dès le devis."),
    ("Faut-il prendre rendez-vous ?",
     "Le rendez-vous est conseillé pour votre confort, mais il n'est pas obligatoire. Nous vous accueillons du mercredi au samedi de 10 h à 18 h, au 2 bis rue de la toison d'or à Hollerich (L-2342 Luxembourg). Il permet de sortir les échantillons, de regarder l'œuvre à la lumière et de parler budget sans file d'attente. Appelez le +352 27 84 94 88 ou écrivez à contact@artcadres.lu : nous répondons sous 48 h ouvrées. Indiquez si possible le format, le type de pièce (papier, toile, objet, restauration) et si vous souhaitez un Click & Collect Nielsen ou un montage artisanal. Parking à 50 m de la boutique."),
    ("Vous déplacez-vous à domicile ?",
     "Oui. Kathia se déplace à domicile pour vous conseiller et pour installer vos œuvres : choix de l'encadrement face au mur, à la lumière réelle de la pièce, accrochage des cadres, pose de cimaises, mise en place d'un grand format. Indiquez-nous l'adresse et ce que vous souhaitez faire lors de la prise de rendez-vous. Le déplacement se fait sur rendez-vous, dans un rayon d'environ 25 km autour de Luxembourg-Ville, plus loin sur demande."),
    ("Puis-je composer mon cadre en ligne sans venir ?",
     "Oui, pour les formats courants Nielsen. Choisissez baguette, passe-partout et verre dans le configurateur : le prix s'affiche tout de suite, sans engagement. Le retrait se fait à la boutique (pas d'envoi postal). Pour une œuvre fragile, un objet, une médaille, un textile, un verre de conservation ou un format hors catalogue, un passage à Hollerich reste le plus sûr. Le configurateur ne voit pas le grain du papier ni l'épaisseur d'un relief : ces choix se font autour de la table, avec les échantillons. Vous pouvez commencer en ligne, puis affiner le montage avec nous, à la boutique."),
    ("Encadrez-vous les très grands formats ?",
     "Oui. Des médailles aux panneaux muraux de plusieurs mètres : nous encadrons et installons sur site, dans un rayon d'environ 25 km autour de Luxembourg-Ville, plus loin pour les comptes suivis (Betzdorf par exemple). Deloitte, Accor, SES et la Bibliothèque nationale du Luxembourg nous ont confié des pièces monumentales et des grands formats posés in situ. Le grand format n'est pas un cadre agrandi : il faut un châssis adapté, un verre ou un plexi calculé, et une pose à deux. Particuliers, artistes et collectionneurs : même exigence. Voir la page dédiée aux grands formats."),
    ("Restaurez-vous les tableaux, ou uniquement l'encadrement ?",
     "Nous restaurons aussi. Vernis jaunis, salissures, petites déchirures, soulèvements de couche picturale : le diagnostic se fait en boutique, selon une méthode de conservation (tests, réversibilité, matériaux adaptés), pas une retouche décorative. Nous ne repeignons pas une œuvre au neuf. L'encadrement et la dorure à la feuille viennent ensuite, quand la pièce le demande. Apportez le tableau sans le démonter vous-même. Devis écrit, aucune intervention sans votre accord."),
    ("Quelle est la différence avec un cadre prêt-à-poser ?",
     "Un cadre de grande surface se choisit au format du commerce. Chez nous, la baguette, le carton pH neutre et le verre sont choisis pour l'œuvre, sa lumière et le mur. Conservation, ajustement au millimètre, finition atelier : ce n'est pas le même métier. Un kit 40 × 50 convient à une affiche. Une aquarelle, une lithographie ou un pastel ont besoin d'un passe-partout sans acide et souvent d'un verre anti-UV. L'express 48 h d'une chaîne limite le catalogue. Nous combinons le Click & Collect Nielsen pour les formats simples et le sur-mesure pour tout ce qui sort de la boîte."),
    ("Quels verres proposez-vous ?",
     "Verre minéral standard (2 mm, chants polis), verre anti-reflet pour le confort visuel, et verres de conservation anti-UV de 55 % à 99 % selon l'œuvre et le budget. Le verre musée (souvent appelé museum) coupe presque tout le rayonnement ultraviolet et réduit les reflets : il est indiqué pour les photographies, les aquarelles et les pièces à transmettre. Un tirage récent en intérieur peu exposé peut rester en verre standard. Nous posons le verre à l'atelier, jamais en kit collé. Le choix se fait autour des échantillons, à la boutique, en tenant compte de la lumière du lieu d'accrochage."),
    ("Établissez-vous des factures pour les entreprises ?",
     "Oui. Devis, facture et pose sur site pour les directions communication, architectes d'intérieur, hôtels et collections d'entreprise. Confidentialité et planning adaptés aux institutions (sièges, halls, bibliothèques). Nous travaillons déjà avec Deloitte, Accor (ibis Styles, Mercure, MGallery), SES à Betzdorf et la Bibliothèque nationale du Luxembourg. Un e-mail avec les cotes, le lieu de pose et le volume suffit à ouvrir le dossier. Paiement et mentions légales : voir nos CGV. Page dédiée : institutions et entreprises."),
    ("Où se trouve la boutique ?",
     "Art'Cadres est à Hollerich, Luxembourg-Ville : 2 bis rue de la toison d'or, L-2342. Tél. +352 27 84 94 88. E-mail contact@artcadres.lu. Horaires : du mercredi au samedi, 10 h à 18 h, avec ou sans rendez-vous. Un savoir-faire d'encadrement né en 1972, repris par Kathia Neumann en 1996. Pose des grands formats dans un rayon d'environ 25 km (Howald, Kirchberg, et au-delà pour les comptes suivis). À la boutique : conseil en encadrement, restauration et dorure, et une galerie. Parking à 50 m. Plan Google Maps sur la page Contact."),
]
faq_html = faq_markup(FAQ_HOME)

gf_objs = [("obj-medailles", "Médailles & décorations"),
           ("obj-vegetal", "Cadres végétaux"),
           ("obj-uniforme", "Tenues & uniformes"),
           ("obj-cuillere", "Objets (couverts, souvenirs)"),
           ("obj-leopard", "Pièces d'exception"),
           ("obj-trefle", "Porte-bonheur & petites pièces")]
gf_objs_html = "".join(
    f'<div class="p-obj"><div class="p-frame"><img src="assets/{s}.jpg" alt="{e(l)}" loading="lazy"></div>'
    f'<span><b>{e(l)}</b></span></div>' for s, l in gf_objs)

avis = [
    ("LuZ De Lor", "Google", "Une adresse de confiance pour tous vos travaux d'encadrement. J'ai amené plusieurs œuvres (affiche, peinture sur toile et photos) qui ont toutes été parfaitement mises en valeur grâce aux conseils de la vendeuse et au travail des artisans. Merci Art'cadres pour votre professionnalisme !"),
    ("Anthony S.", "Google", "J'ai confié l'agrandissement et la mise en cadre d'une photo, je suis ravi du résultat. Le travail est soigné, de très haute qualité, et le service impeccable."),
    ("Claudine Arendt", "Google", "Charmant accueil dans un cadre chaleureux, conseil personnalisé et professionnel. Vaste choix de cadres sur mesure, finition de qualité. Absolument à recommander."),
    ("Samuel Gori", "Google", "Tout simplement parfait du début à la fin. Un travail d'une grande qualité avec de très bons conseils et une attention du détail, tout en maîtrisant le coût final. Je vais refaire appel à leurs services sans tarder !"),
    ("Catherine Christmann", "Google", "L'encadrement de notre lithographie est juste parfait. Votre savoir-faire a sublimé l'œuvre. Merci pour la qualité de votre travail et le soin apporté aux finitions."),
]
avis_cards = "".join(
    f'<div class="p-card avis-card{" avis-card--extra" if i >= 3 else ""}"><div class="p-stars">★★★★★</div>'
    f'<p class="p-avquote">« {e(t)} »</p><div class="p-meta">'
    f'<span class="name">{e(n)}</span><span class="p-src">· {e(s)}</span></div></div>'
    for i, (n, s, t) in enumerate(avis))
AVIS_GOOGLE_URL = "https://www.google.com/maps?cid=961735473174028194"

POLAROIDS = [
    ("assets/boutique-kathia.jpg", "Kathia Neumann dans la boutique Art'Cadres à Hollerich"),
    ("assets/boutique-salle.jpg", "La boutique Art'Cadres à Hollerich, échantillons Nielsen"),
    ("assets/boutique-mur.jpg", "Mur de baguettes de la boutique"),
    ("assets/boutique-salle-2.jpg", "Intérieur de la boutique Art'Cadres"),
    ("assets/kathia-grand-format.jpg", "Kathia Neumann et un grand format"),
]

accueil_body = f'''<section id="acc">
<div class="p-hero-home">
  <div class="p-hw">
    <div class="p-gtrusts">
    <a class="p-gtrust" href="#avis">
      <span class="p-gtrust__stars" aria-hidden="true">★★★★★</span>
      <strong>4,7/5</strong>
      <span>Avis Google</span>
    </a>
    </div>
    <h1 class="p-h1">Encadreur d'art à Luxembourg</h1>
    <div class="p-lead"><p>Depuis plus de 30 ans, Kathia Neumann met son savoir-faire artisanal au service de vos œuvres, photographies et objets.</p><p>Nous réalisons des encadrements sur mesure, du plus classique au plus contemporain, et proposons également des services de restauration, de dorure et de nettoyage de tableaux.</p><p>Chaque pièce est unique. Nous lui accordons le même soin et la même exigence, avec des conseils personnalisés pour trouver l'encadrement qui saura la mettre en valeur et la préserver.</p></div>
    <div class="p-btns">{btn_orange("Prendre rendez-vous", "contact.html#rdv")} {btn_plain("Voir le prix de mon cadre en ligne", "configurateur.html")}</div>
  </div>
  {polaroid_stack(POLAROIDS)}
</div>
<div class="p-w">
  <div class="p-services reveal-in">{svc_html}</div>
  <div class="p-story reveal">
    <div class="p-intro"><h2>Un savoir-faire transmis depuis 1972</h2><div class="p-body"><p>L'histoire débute à Metz en 1972, autour d'un métier, d'un savoir-faire artisanal et d'une passion pour l'encadrement.</p><p>Forte de plus de 30 ans d'expérience, Kathia Neumann poursuit aujourd'hui cette histoire au Luxembourg avec Art'Cadres, en associant tradition artisanale, exigence et regard contemporain.</p><p>De l'œuvre personnelle à la pièce de collection, du petit format aux réalisations monumentales, chaque projet bénéficie de la même attention. Particuliers, artistes, galeries, architectes et institutions nous confient leurs œuvres pour des réalisations entièrement sur mesure.</p><p>Notre atelier propose également des tirages photographiques, y compris en grand format, ainsi que des solutions adaptées aux projets les plus spécifiques.</p></div></div>
    <figure><div class="p-frame"><img src="assets/boutique-salle.jpg" alt="La boutique Art'Cadres à Hollerich" width="1200" height="900" loading="eager"></div></figure>
  </div>
  {metier_grid("Art'Cadres Luxembourg", [
    ("assets/histoire-atelier-1.jpg", "Encadrement sur mesure",
     "Baguette, passe-partout et verre choisis pour l'œuvre.",
     "encadrement-sur-mesure.html", True),
    ("assets/std-nielsen-c2.jpg", "Cadres Nielsen",
     "Aluminium ou bois, à composer en ligne, à retirer selon les stocks disponibles.",
     "encadrement-standard.html", False),
    ("assets/kathia-grand-format.jpg", "Grands formats",
     "Des médailles aux panneaux de plusieurs mètres, pose sur site.",
     "encadrement-grand-format.html", False),
    ("assets/rest-apres.jpg", "Restauration & dorure",
     "Tableaux restaurés, cadres et miroirs dorés à la feuille.",
     "dorures-restauration.html", True),
    ("assets/tirage-photos-1.jpg", "Tirage photo",
     "Petits et grands formats, du 10 × 15 au 90 × 120 cm, sur papier photo professionnel.",
     "tirage-photo.html", False),
    ("assets/gal-01.jpg", "Galerie d'art",
     "Une collection choisie, encadrée et mise en lumière.",
     "notre-galerie.html", False),
  ])}
  <div class="p-cta p-cta--rich reveal">
    <div class="p-cta__copy">
      <h2>Le prix de votre cadre, tout de suite</h2>
      <p>Choisissez baguette, passe-partout et verre. Le prix s'affiche en direct, sans vous déplacer, sans engagement.</p>
      <div class="p-cta__action">{btn_orange("Composer mon cadre et voir le prix", "configurateur.html")}<p class="p-cta__note">Click &amp; Collect selon stock</p></div>
    </div>
    <figure class="p-cta__fig">
      <div class="p-frame"><img src="assets/boutique-collage.jpg" alt="La boutique Art'Cadres à Hollerich : showroom, échantillons et espace galerie" loading="lazy"></div>
    </figure>
  </div>
</div>
</section>
<section id="conf" class="section"><div class="p-w">
<h2 class="p-h2 reveal-in">Des institutions, des marques et des artistes nous confient leurs œuvres</h2>
<p class="p-sub reveal-in">Deloitte, Accor, SES, la Bibliothèque nationale du Luxembourg, Maison Heler et M.Chat : nous encadrons leurs collections avec la même exigence artisanale.</p>
{ref_logo_strip(REF_LOGOS)}
{ref_vignettes(REF_VIGNETTES)}
<div class="p-cta reveal-in">{btn_orange("Demander un devis institutionnel", "contact.html")} {btn_plain("Voir toutes nos références", "institutions-entreprises.html")}</div>
</div></section>
<section id="gf" class="section"><div class="p-w">
<div class="p-feat reveal">
  <div><p class="p-stat">Du format intime au monumental</p><h2>Nous encadrons et installons sur site</h2><p>Des médailles aux panneaux muraux de plusieurs mètres : nous maîtrisons l'encadrement sur mesure et la pose en entreprise, pour les particuliers comme pour les institutions.</p><div class="p-cta">{btn_plain("Page grands formats", "encadrement-grand-format.html")}</div></div>
  <div class="p-imgs"><div class="p-frame"><img src="assets/kathia-grand-format.jpg" alt="Kathia Neumann et un grand format avant la pose" loading="lazy"></div><div class="p-frame"><img src="assets/ent-oeuvre-situ.jpg" alt="Grand format encadré, en situation" loading="lazy"></div></div>
</div>
<h3 class="p-objh reveal">Nous encadrons tout type d'objet</h3>
<div class="p-objs reveal">{gf_objs_html}</div>
</div></section>
<section id="real" class="section section--alt"><div class="p-w">
<h2 class="p-h2 reveal">Réalisations encadrées</h2>
<p class="p-sub reveal">Illustrations, aquarelles, lithographies, photographies et pièces anciennes : voici une sélection de nos encadrements sur mesure.</p>
<div class="gal-teaser reveal">{gal_teaser_html}</div>
<div class="p-cta reveal">{btn_plain("Explorer la galerie", "notre-galerie.html#realisations")}</div>
</div></section>
<section id="faq" class="section"><div class="p-w">
<div class="faq-split reveal">
  <div class="faq-main">
    <h2 class="p-h2">Questions fréquentes</h2>
    <div class="faq">{faq_html}</div>
  </div>
  <aside class="faq-aside">
    <h3>Art'Cadres Luxembourg</h3>
    <p class="faq-aside__lead">Nous vous accueillons avec ou sans rendez-vous, du mercredi au samedi, et nous nous déplaçons à domicile.</p>
    <dl class="faq-aside__dl">
      <div><dt>Téléphone</dt><dd><a href="tel:+35227849488">+352 27 84 94 88</a></dd></div>
      <div><dt>E-mail</dt><dd><a href="mailto:contact@artcadres.lu">contact@artcadres.lu</a></dd></div>
      <div><dt>Adresse</dt><dd>2 bis rue de la toison d'or<br>L-2342 Luxembourg</dd></div>
      <div><dt>Horaires</dt><dd>Mercredi au samedi<br>10 h à 18 h</dd></div>
      <div><dt>Accès</dt><dd>Parking à 50 m</dd></div>
      <div><dt>À domicile</dt><dd>Conseil et installation chez vous</dd></div>
    </dl>
    <div class="faq-aside__cta">{btn_orange("Prendre rendez-vous", "contact.html#rdv")}</div>
  </aside>
</div>
</div></section>
<section id="avis" class="section"><div class="p-w">
<h2 class="p-h2 reveal">Ils nous ont fait confiance, ils en parlent</h2>
<div class="p-badges reveal">
  <div class="p-badge">
    <span class="v">4,7/5</span><span class="s">★★★★★</span>
    <span class="m">Avis Google de Maison Neumann</span>
  </div>
</div>
<div class="p-avis-wrap reveal">
  <div id="avis-list" class="p-avis is-collapsed">{avis_cards}</div>
  <div class="p-avis-actions">
    <button class="btn2 avis-more" type="button" data-avis-toggle aria-expanded="false" aria-controls="avis-list">Voir plus d'avis</button>
    <a class="btn2" href="{AVIS_GOOGLE_URL}" target="_blank" rel="noopener">Voir tous les avis sur Google</a>
  </div>
</div>
</div></section>'''

# ---- Impression photo · Décoration · Espace d'exposition (nouvelles sections accueil) ----
tirage_section = '''<section id="tirage" class="section"><div class="p-w">
  <div class="p-story reveal">
    <div class="p-intro">
      <span class="p-eyebrow">Tirage photo</span>
      <h2>Impression photo haute qualité</h2>
      <div class="p-body">
        <p>Nous réalisons vos tirages photo, du petit au grand format, à partir de vos fichiers numériques.</p>
        <p>Pour les grands formats, nous travaillons sur traceur Epson afin d'obtenir une impression précise et fidèle aux couleurs.</p>
        <p>Apportez votre fichier sur clé USB ou envoyez-le par e-mail : nous nous occupons du reste.</p>
      </div>
      <div class="p-cta"><a class="btn2" href="tirage-photo.html">Découvrir le tirage photo</a></div>
    </div>
    <figure><div class="p-frame"><img src="assets/tirage-affiches.jpg" alt="Tirages photo et affiches prêts à encadrer" loading="lazy"></div></figure>
  </div>
</div></section>
'''
deco_section = '''<section id="deco" class="section section--alt"><div class="p-w">
  <div class="p-story p-story--flip reveal">
    <div class="p-intro">
      <span class="p-eyebrow">Nouveau service</span>
      <h2>Conseil en décoration intérieure</h2>
      <div class="p-body">
        <p>Art'Cadres Luxembourg propose un accompagnement personnalisé pour repenser et relooker votre intérieur, en partenariat avec un architecte décorateur.</p>
        <p>Peintures, papiers peints, mobilier, luminaires, matières, couleurs et mise en valeur des œuvres : chaque détail est étudié pour créer un intérieur harmonieux, élégant et à votre image.</p>
        <p>Du simple conseil déco à un projet plus complet, nous vous accompagnons dans la transformation de votre espace.</p>
      </div>
    </div>
    <figure><div class="p-frame"><img src="assets/boutique-salle-2.jpg" alt="Intérieur de la boutique Art'Cadres à Hollerich" loading="lazy"></div></figure>
  </div>
</div></section>
'''
expo_section = '''<section id="expo" class="section"><div class="p-w">
  <div class="p-story reveal">
    <div class="p-intro">
      <span class="p-eyebrow">Galerie</span>
      <h2>Espace d'exposition</h2>
      <div class="p-body">
        <p>Art'Cadres Luxembourg accueille également une salle d'exposition dédiée aux artistes et artisans d'art.</p>
        <p>Un espace pensé pour mettre en lumière des œuvres originales, des savoir-faire et des créations uniques, au fil d'expositions et de rencontres.</p>
        <p>Peinture, sculpture, verre, bronze, métiers d'art : notre galerie se veut un lieu vivant de découverte et de partage au cœur de Luxembourg.</p>
      </div>
      <div class="p-cta"><a class="btn2" href="notre-galerie.html#expo-vente">Voir l'expo-vente</a></div>
    </div>
    <figure><div class="p-frame"><img src="assets/gal-16.jpg" alt="Œuvres exposées à la vente, accrochées sur cimaises" loading="lazy"></div></figure>
  </div>
</div></section>
'''
accueil_body = accueil_body.replace('<section id="real"', tirage_section + deco_section + expo_section + '<section id="real"', 1)

# ================= NOTRE HISTOIRE =================
hist_body = f'''<section class="section"><div class="p-w">
{content_hero("Art'Cadres · Luxembourg", "Notre histoire", "<p>Une histoire de passion et de savoir-faire transmise depuis 1972.</p><p>Né à Metz en 1972, notre savoir-faire dans l'encadrement d'art s'est construit et transmis au fil des décennies. Depuis 2014, cette expérience se poursuit au Luxembourg avec Art'Cadres, un espace dédié à l'encadrement sur mesure, à la restauration, à la dorure et à la mise en valeur des œuvres.</p><p>Aujourd'hui, Art'Cadres évolue et s'ouvre également à l'art et aux métiers d'art, avec une sélection d'artistes et de créateurs présentée au sein de notre espace. Plus de 50 ans d'histoire, et toujours la même volonté : mettre en valeur, protéger et transmettre ce qui vous est précieux.</p>", "assets/boutique-salle.jpg", "La boutique Art'Cadres à Hollerich, Luxembourg-Ville", eager_img=True, wide=True)}
<div class="hist-stats reveal">
  <div><span class="hist-stats__n">1972</span><span class="hist-stats__l">Les débuts de l'atelier</span></div>
  <div><span class="hist-stats__n">50+</span><span class="hist-stats__l">ans d'histoire</span></div>
  <div><span class="hist-stats__n">25 km</span><span class="hist-stats__l">conseil et pose à domicile autour de Luxembourg-Ville</span></div>
  <div><span class="hist-stats__n">4,7</span><span class="hist-stats__l">avis Google Luxembourg</span></div>
</div>
{content_story("De Metz à Luxembourg", [
    "L'aventure débute à Metz en 1972, avec la création de l'atelier familial d'encadrement.",
    "Après avoir repris l'entreprise en 1996, Kathia Neumann développe et fait évoluer ce savoir-faire pendant près de vingt ans avant de lui donner une nouvelle dimension au Luxembourg.",
    "En 2014, Art'Cadres s'installe à Luxembourg-Hollerich, avec la volonté d'offrir le même niveau de conseil, d'exigence et de savoir-faire artisanal à une clientèle luxembourgeoise.",
    "Aujourd'hui, Art'Cadres accompagne particuliers, collectionneurs, artistes, galeries, architectes d'intérieur, entreprises et institutions, de l'encadrement d'une pièce unique aux projets les plus ambitieux.",
])}
<div class="p-list reveal">{content_list("Repères", [
    ("1972", "Création de l'atelier familial à Metz."),
    ("1996", "Kathia Neumann reprend l'entreprise."),
    ("2014", "Art'Cadres s'installe à Luxembourg-Hollerich."),
    ("2026", "Un nouvel espace Art'Cadres, repensé autour de l'encadrement, de l'art et des métiers d'art."),
])}</div>
<div class="bio-grid reveal">
  <article class="bio-card">
    <h3>Kathia Neumann</h3>
    <p class="bio-card__role">Fondatrice · Encadreur d'art</p>
    <p>Kathia Neumann dirige Art'Cadres Luxembourg. Plus de trente ans de métier : lecture de l'œuvre, choix des moulures, montages muséaux, suivi des commandes institutionnelles. Elle reçoit chaque client sur rendez-vous : conseil à la table, pas de cadre anonyme de grande surface. Les séries Deloitte, Accor, SES et les grands formats de la Bibliothèque nationale passent par cet interlocuteur unique.</p>
  </article>
  <article class="bio-card">
    <h3>Restauration &amp; dorure</h3>
    <p class="bio-card__role">Tableaux anciens · patrimoine familial</p>
    <p>Nous restaurons les tableaux anciens et redorons cadres, miroirs et objets à la feuille. Diagnostic en boutique, méthode de conservation (tests, réversibilité, matériaux adaptés) et devis écrit : aucune intervention sans votre accord. Nous ne repeignons pas une œuvre au neuf. Page dédiée : dorure et restauration.</p>
  </article>
</div>
{icon_row([
    ("ruler", "Encadrement sur mesure", "Baguette, passe-partout et verre choisis pour l'œuvre, son format et son accrochage."),
    ("photo", "Restauration de tableaux", "Conservation et remise en valeur des pièces anciennes."),
    ("frame", "Dorure à la feuille", "Cadres, miroirs et objets dorés selon les techniques traditionnelles."),
    ("bag", "Galerie d'art", "Une collection coup de cœur, encadrée et mise en lumière."),
], extra=" p-icos--4")}
{strip(["assets/kathia-portrait.jpg", "assets/histoire-atelier-2.jpg", "assets/histoire-atelier-1.jpg"], 3, ["Kathia Neumann et un grand format", "Cadres protégés, prêts pour la livraison", "Une œuvre encadrée sur mesure"], large=True)}
<div class="hist-end">
  <p class="p-note">Un dessin de famille ou une commande institutionnelle : le même atelier, le même soin, en toute confidentialité.</p>
  {btn_orange("Prendre rendez-vous", "contact.html#rdv")}
</div>
</div></section>'''

# ================= ENCADREMENT SUR MESURE =================
FAQ_MESURE = [
    ("Combien coûte un cadre sur mesure à Luxembourg ?",
     "Le tarif suit le format, la baguette, le passe-partout et le verre. Un Nielsen courant se chiffre en ligne. Un montage muséal, une Marie-Louise, un objet ou un grand format se devisent à la boutique, sans engagement."),
    ("Quelle est la différence avec un cadre Nielsen prêt-à-poser ?",
     "Le standard Nielsen convient aux formats du catalogue, retrait selon les stocks disponibles. Le sur-mesure commence quand le format, l'épaisseur, le verre de conservation ou l'objet sortent de cette boîte."),
    ("Quels délais pour un encadrement artisanal ?",
     "Quelques jours pour une baguette en stock. Plusieurs semaines si la moulure se commande, si le verre musée arrive, ou si la pièce demande un châssis hors norme."),
    ("Encadrez-vous les objets, médailles et textiles ?",
     "Oui : médailles, maillots, végétaux, couverts, pièces en relief. La rehausse maintient le verre au-dessus du volume. Apportez l'objet, ne le forcez pas dans un cadre plat."),
]
mesure_body = f'''<section class="section"><div class="p-w">
{content_hero("Sur mesure", "Encadrement sur mesure au Luxembourg", "<p>Chaque œuvre est unique. Son encadrement doit l'être aussi.</p><p>Chez Art'Cadres Luxembourg, nous vous accompagnons dans la création d'un encadrement entièrement sur mesure, pensé pour mettre en valeur votre œuvre, la protéger et s'intégrer harmonieusement à votre intérieur.</p><p>Tableaux, œuvres sur papier, photographies, affiches, textiles ou objets : nous prenons le temps de vous conseiller pour trouver l'encadrement juste, adapté à votre œuvre, à vos goûts et à votre intérieur.</p>", "assets/histoire-atelier-1.jpg", "Une œuvre encadrée sur mesure", eager_img=True)}
<h2 class="p-h2 reveal">Nos techniques signature</h2>
{tech_cards([
    ("assets/tech-caisse-americaine.jpg", "La caisse américaine",
     "Large gamme et tous les budgets. L'œuvre flotte dans le cadre, en léger retrait, sans toucher le verre. Très demandée pour l'art contemporain et la photographie."),
    ("assets/tech-plexi.jpg", "La création plexi",
     "Quand votre cadre devient plus qu'un cadre : une déco élégante qui sublime votre œuvre."),
    ("assets/tech-biseau-anglais.jpg", "Le biseau anglais",
     "Entièrement fait à la main, couleurs et taille personnalisées : un savoir-faire proche de l'excellence."),
    ("assets/tech-cadre-neon.jpg", "Le cadre néon",
     "Pour mettre du peps et de la couleur sur vos murs."),
])}
</div></section>
<section class="section section--alt"><div class="p-w">
<div class="p-story reveal">
  <div class="p-intro"><h2>La baguette</h2><div class="p-body"><p>Le cadre lui-même, choisi pour l'œuvre, le mur et votre budget. Des centaines d'échantillons à la boutique, dans tous les styles : bois naturel en massif ou en placage, couleurs vives ou pastel, lignes pures aux finitions métallisées, dorures et patines à l'ancienne.</p></div></div>
  <figure><div class="p-frame"><img src="assets/boutique-mur.jpg" alt="Mur de baguettes et moulures à la boutique" width="1200" height="465" loading="lazy"></div></figure>
</div>
<div class="p-story p-story--flip reveal">
  <div class="p-intro"><h2>Le passe-partout</h2><div class="p-body"><p>Le carton biseauté placé entre l'œuvre et le verre. Il donne de l'air au sujet et empêche le papier de toucher la vitre. Contrecollé pH neutre et sans acide, pour que l'œuvre traverse le temps sans jaunir.</p></div></div>
  <figure><div class="p-frame"><img src="assets/ac-mesure-1.jpg" alt="Passe-partout et cartons de conservation" width="1200" height="900" loading="lazy"></div></figure>
</div>
<h2 class="p-h2 reveal">Le verre, selon l'œuvre</h2>
<p class="p-sub reveal">Le verre protège l'œuvre, et c'est à travers lui que l'œuvre se regarde. Selon la pièce, nous cherchons moins de reflets, plus de filtrage anti-UV, ou les deux.</p>
{compare_table("",
    ["Verre", "Usage", "Filtrage UV", "Reflets"],
    [
        ("Minéral 2 mm", "Affiches, tirages récents peu exposés", "Faible", "Présents"),
        ("Anti-reflet", "Intérieurs lumineux, confort visuel", "Variable", "Atténués"),
        ("Conservation 55 à 99 %", "Aquarelles, photos, pièces à transmettre", "Élevé", "Selon gamme"),
        ("Musée (museum)", "Œuvres sensibles, collections", "Jusqu'à 99 %", "Très faibles"),
    ])}
</div></section>
<section class="section"><div class="p-w">
<div class="p-story reveal">
  <div class="p-intro"><h2>Pour qui nous travaillons</h2><div class="p-body"><p>Professionnels, particuliers, architectes et décorateurs : le même atelier, avec le même soin. Nous avons encadré aussi bien des œuvres de famille que des pièces exposées au Centre Pompidou.</p><p>Le rendez-vous à la boutique sert à ça : sortir les échantillons, poser l'œuvre sur la table, parler de la lumière du lieu d'accrochage et du budget.</p></div></div>
  <figure><div class="p-frame"><img src="assets/boutique-kathia.jpg" alt="Kathia Neumann à la boutique Art'Cadres" width="1000" height="1250" loading="lazy"></div></figure>
</div>
<h3 class="p-objh reveal">Nous encadrons tout type d'objet</h3>
<div class="p-objs reveal">{gf_objs_html}</div>
</div></section>
<section class="section section--alt"><div class="p-w">
{faq_section("Questions sur le sur-mesure", FAQ_MESURE)}
<div class="p-endcta reveal"><h2>Parlons de votre projet</h2><p>Apportez l'œuvre ou ses cotes. Nous regardons ensemble le sujet, la lumière et le budget, à la boutique ou chez vous.</p><div class="p-cta">{btn_orange("Prendre rendez-vous", "contact.html#rdv")} {btn_plain("Composer votre cadre en ligne", "configurateur.html")}</div></div>
</div></section>'''

# ================= ENCADREMENT STANDARD =================
FAQ_STANDARD = [
    ("Mon format n'entre pas dans le catalogue, que faire ?",
     "Nous passons au sur-mesure. La baguette est coupée à vos cotes, avec le passe-partout et le verre choisis pour l'œuvre. Le prix se décide alors sur devis à la boutique, et non dans le configurateur."),
    ("Bois ou aluminium : que choisir ?",
     "L'aluminium se démonte et se remonte facilement (tournettes rivetées, verre minéral 2 mm). Le bois offre davantage de styles : doré, brut, couleur. Les deux sont Nielsen, FSC®, fabriqués en Allemagne."),
    ("Puis-je voir les baguettes avant de commander ?",
     "Oui. Le configurateur donne le prix. Les échantillons sont au mur de la boutique. Un rendez-vous de dix minutes évite souvent un échange de teinte."),
]
standard_body = f'''<section class="section"><div class="p-w">
{content_hero("Cadres standards", "Cadres standards Nielsen à Luxembourg", "<p>La qualité d'un beau cadre, adaptée à votre budget.</p><p>Référence incontournable du cadre standard, Nielsen propose des cadres en aluminium et en bois, fabriqués en Allemagne et certifiés FSC®, reconnus pour leur qualité, leur élégance et leur design intemporel.</p><p>Du petit au grand format, découvrez un large choix de dimensions, couleurs et finitions, pour trouver la solution adaptée à votre œuvre comme à votre budget.</p>", "assets/std-compo-bw.jpg", "Cadres Nielsen bois et aluminium mis en scène", eager_img=True)}
</div></section>
<section class="section section--alt"><div class="p-w">
<h2 class="p-h2 reveal">Bois ou aluminium, ce que vous obtenez</h2>
{icon_row([("frame", "Les cadres bois", "Dorés, bruts ou en couleur : du bois naturel aux finitions métallisées, en passant par les patines à l'ancienne."), ("size", "Les cadres aluminium", "Ils se montent et se démontent à la main, sans outil. Tournettes rivetées sur dos MDF, verre minéral 2 mm à chants polis."), ("shield", "Certifiés FSC®, fabriqués en Allemagne", "Bois issu de forêts gérées de façon responsable. Nous sommes revendeur Nielsen à Luxembourg.")])}
{strip(["assets/std-portrait-situ.jpg", "assets/std-arbre-situ.jpg"], 2, ["Cadre fin et tirage contemporain, en situation", "Caisse noire et photographie, intérieur contemporain"])}
</div></section>
<section class="section"><div class="p-w">
<div class="p-story reveal">
  <div class="p-intro"><h2>Composez, retirez selon les stocks</h2><div class="p-body"><p>Vous composez baguette, passe-partout et verre en ligne. Le prix s'affiche tout de suite, et le retrait se fait à Hollerich, en fonction des stocks disponibles.</p><p>Nielsen n'est pas un cadre de grande surface : verre minéral, cartons conçus pour l'encadrement, bois certifié FSC®. Les gammes du configurateur, du bois naturel aux finitions dorées, sont aussi celles du stock à Hollerich.</p></div></div>
  <figure><div class="p-frame"><img src="assets/std-nielsen-c2.jpg" alt="Cadre Nielsen C2 aluminium 30 x 40, fabriqué en Allemagne, certifié FSC" width="1179" height="784" loading="lazy"></div></figure>
</div>
{compare_table("Cadre Nielsen ou sur‑mesure : lequel vous faut-il ?",
    ["", "Cadre Nielsen, en ligne", "Sur-mesure, en boutique"],
    [
        ("Pour quelle œuvre", "Photo, affiche, diplôme, tirage dont le format entre dans la grille Nielsen", "Œuvre fragile, objet en volume, médaille, très grand format, pièce à transmettre"),
        ("Délai", "Selon les stocks disponibles à Hollerich", "De quelques jours à plusieurs semaines"),
        ("Prix", "Affiché en direct dans le configurateur", "Sur devis, établi en boutique une fois l'œuvre vue"),
        ("Verre et passe-partout", "Parmi les options proposées par le configurateur", "Choisis pour l'œuvre : verre de conservation, carton sans acide, Marie-Louise"),
        ("Où cela se décide", "En ligne, puis retrait à Hollerich", "Autour de la table, devant les échantillons"),
    ])}
</div></section>
<section class="section section--alt"><div class="p-w">
{faq_section("Questions cadres Nielsen", FAQ_STANDARD)}
<div class="p-endcta reveal"><h2>Votre cadre Nielsen, en quelques clics</h2><p>Composez baguette, passe-partout et verre en ligne : le prix s'affiche tout de suite. Retrait au Click &amp; Collect à Hollerich.</p><div class="p-cta">{btn_orange("Accéder au configurateur", "configurateur.html")} {btn_plain("Prendre rendez-vous", "contact.html#rdv")}</div></div>
</div></section>'''

# ================= DORURES & RESTAURATION =================
FAQ_DORURES = [
    ("Restaurez-vous tous les tableaux anciens ?",
     "Nous étudions chaque pièce avant de nous engager. Selon l'état (vernis jauni, salissures, déchirure, soulèvement de couche), nous proposons une intervention de conservation. Diagnostic et devis écrit avant tout geste, aucune intervention sans votre accord."),
    ("Combien coûte une restauration de tableau ?",
     "Le prix suit l'état, pas le format seul. Un vernis jauni n'est pas une déchirure, une déchirure n'est pas un soulèvement de couche. Diagnostic en boutique, devis écrit, aucune intervention sans votre accord. Merci de ne pas démonter le cadre vous-même."),
    ("Restaurez-vous aussi les cadres dorés ?",
     "Oui. Dorure à la feuille d'or (apprêts, bol, brunissoir), pas une peinture métallisée. Cadres, miroirs, consoles, statues, ferronnerie. Nous ne remplaçons pas un cadre ancien par du plastique doré."),
    ("En combien de temps ?",
     "Après diagnostic. Les séchages ne se précipitent pas. Un nettoyage de vernis et une dorure locale se comptent en semaines, pas en 48 h. Nous posons un planning avec vous dès le devis."),
]
dorures_body = f'''<section id="dor" class="section"><div class="p-w">
{content_hero("Dorure & restauration", "Restauration de tableaux au Luxembourg", "<p>Préserver une œuvre, c'est aussi préserver son histoire.</p><p>Avec le temps, vernis jaunis, poussières, salissures, déchirures ou autres altérations peuvent modifier l'aspect d'un tableau et fragiliser sa conservation. Chez Art'Cadres Luxembourg, chaque œuvre fait l'objet d'un examen attentif avant toute intervention, afin de déterminer les soins les plus adaptés à son état et à sa nature.</p><p>Nettoyage, restauration, conservation ou dorure, nous vous accompagnons avec une priorité : respecter l'œuvre, son histoire et son intégrité.</p>", "assets/rest-apres.jpg", "Dorure d'un cadre à la feuille", eager_img=True)}
{icon_row([("shield", "Diagnostic sur place", "Nous étudions chaque œuvre avant toute intervention."), ("photo", "Restauration de tableaux", "Nettoyage, consolidation et harmonisation, dans le respect de la matière."), ("frame", "Dorure à la feuille", "Cadres, miroirs et objets dorés selon les techniques traditionnelles.")])}
{rest_gallery()}
{client_restoration_gallery()}
</div></section>
<section class="section section--alt"><div class="p-w">
{content_story("Le diagnostic, avant le geste", [
    "Apportez le tableau à la boutique, sans le démonter. Un cadre mal retiré arrache parfois la toile ou le papier. Nous regardons la couche picturale, le châssis, les soulèvements, les manques, le vernis, puis nous disons ce qui se fait, ce qui se discute, et ce que nous refusons : repeindre une œuvre « au neuf », masquer une lacune sous un aplat décoratif, remplacer un cadre ancien par une imitation plastique.",
    "Le devis est écrit. Aucune intervention sans votre accord. Les étapes classiques, selon l'état : dépoussiérage, tests de solubilité, allègement de vernis jauni, consolidation d'une déchirure, masticage ponctuel, réintégration mesurée, vernis final. Chaque geste vise à retrouver la présence de la pièce, pas à inventer un tableau plus jeune que son auteur.",
])}
<h2 class="p-h2 reveal">Diagnostic, dorure, limites</h2>
{icon_row([("shield", "Diagnostic", "Étude de l'œuvre avant toute intervention. Devis écrit, aucune intervention sans votre accord."), ("frame", "Dorure à la feuille", "Feuille d'or sur cadres, miroirs, consoles, statues et ferronnerie. Apprêts, bol, brunissoir, pas une peinture métallisée."), ("doc", "Ce que nous ne faisons pas", "Nous ne repeignons pas une œuvre au neuf. Nous ne remplaçons pas un cadre ancien par du plastique doré.")])}
</div></section>
<section class="section"><div class="p-w">
<div class="bio-card bio-card--solo reveal">
  <h2>Notre approche de la restauration</h2>
  <p>Restaurer n'est pas « rafraîchir ». Chaque tableau ancien est d'abord diagnostiqué, puis traité selon une méthode de conservation : interventions réversibles, matériaux adaptés, respect de la matière et de l'intention d'origine. Nous n'effaçons pas l'histoire d'une pièce pour la rendre « neuve ». Restauration et encadrement par la même équipe : une fois la pièce stabilisée, nous choisissons avec vous le cadre et le verre.</p>
</div>
</div></section>
<section class="section section--alt"><div class="p-w">
{faq_section("Questions restauration et dorure", FAQ_DORURES)}
<div class="p-endcta reveal"><h2>Confiez-nous votre tableau</h2><p>Apportez l'œuvre pour un diagnostic et un devis écrit, sans engagement. Merci de ne pas la démonter vous-même.</p><div class="p-cta">{btn_orange("Demander un diagnostic", "contact.html")}</div></div>
</div></section>'''

DORURE_VIDEO = ('<video class="hero-video" poster="assets/dorure-poster.jpg" autoplay muted loop '
                'playsinline preload="metadata" '
                'aria-label="Pose de feuille d\'or sur un cadre, atelier de dorure et restauration Art\'Cadres">'
                '<source src="assets/dorure.mp4" type="video/mp4"></video>')
dorures_body = dorures_body.replace(
    '<img src="assets/rest-apres.jpg" alt="Restauration de tableaux au Luxembourg" width="1200" height="900" loading="eager">',
    DORURE_VIDEO)

# ================= INSTITUTIONS & ENTREPRISES =================
INST_CASES = [
    ("assets/ref-deloitte-hall.jpg", "Deloitte Luxembourg", "Grand compte · B2B",
     "Panneaux muraux monumentaux et œuvres contemporaines : étude du lieu, fabrication sur mesure et pose sur site dans les bureaux du Grand-Duché. Le grand format n'est pas un cadre agrandi : châssis, verre ou plexi, accrochage à deux. Confidentialité de chantier, planning hors heures d'ouverture si le hall l'exige."),
    ("assets/ref-accor.jpg", "Accor · ibis Styles, Mercure, MGallery", "Hôtellerie",
     "Encadrements pour plusieurs établissements : art contemporain et photographies dans les espaces communs et les chambres. Finitions pensées pour le flux hôtelier (maintenance, séries identiques, remplacement d'une pièce sans tout recommencer). Facture et suivi par site."),
    ("assets/ref-maisonheler.jpg", "Maison Heler, Metz", "Hôtellerie premium",
     "Le bar de l'hôtel signé Philippe Starck : moulures et finitions artisanales pour un lieu iconique de l'hôtellerie lorraine. Preuve que nous travaillons aussi hors frontières."),
    ("assets/ref-ses-site.jpg", "SES", "Satellites · Betzdorf", "Fournisseur du groupe de satellites sur son site de Betzdorf : cadres et présentations pour les espaces et les collections d'entreprise. Betzdorf est hors du rayon 25 km courant : nous y allons pour les comptes suivis."),
    ("assets/biblio-kathia.jpg", "Bibliothèque nationale du Luxembourg", "Institution culturelle",
     "Grand format in situ : nous maîtrisons l'encadrement et la pose de pièces monumentales pour les institutions patrimoniales. Nous assurons la conservation du papier, choisissons un verre adapté et travaillons avec discrétion dans les salles."),
    ("assets/ref-mchat.jpg", "M.Chat · Thoma Vuille", "Artiste",
     "Collaboration avec l'artiste : encadrements sur mesure pour des œuvres iconiques du street-art international. Caisse américaine et aluminium selon la pièce, pour la galerie comme pour le collectionneur."),
]

institutions_body = f'''<section class="section"><div class="p-w">
{content_hero("Institutions & entreprises", "Encadrement pour entreprises et institutions",
"<p>Nous accompagnons entreprises, institutions, architectes d'intérieur, décorateurs, galeries et directions de communication dans leurs projets d'encadrement et de mise en valeur de leurs espaces.</p><p>De l'encadrement d'une œuvre unique à l'aménagement de séries ou de projets grand format, nous étudions chaque demande et proposons des solutions adaptées à l'esthétique du lieu, aux contraintes techniques et au budget. Nous pouvons également assurer la livraison et l'installation sur site, pour une prise en charge complète du projet.</p><p>Fort d'un savoir-faire transmis depuis 1972, Art'Cadres accompagne depuis de nombreuses années des acteurs de référence au Luxembourg, parmi lesquels Deloitte, Accor, SES et la Bibliothèque nationale du Luxembourg.</p>",
"assets/gf-deloitte-1.jpg", "Pose d'un grand format pour Deloitte", eager_img=True)}
{logo_block(REF_LOGOS)}
<h2 class="p-h2 reveal">Références nommées</h2>
<p class="p-sub reveal">Six références que nous pouvons citer. Chacune a suivi le même chemin : un devis chiffré, une fabrication sur mesure, une pose sur site.</p>
{client_cards(INST_CASES)}
<h2 class="p-h2 reveal">Nos réalisations en entreprise et en institution</h2>
<p class="p-sub reveal">Œuvres et photographies encadrées, installées dans les bureaux, halls et espaces d'accueil de nos clients.</p>
<div class="realisations reveal">
  <figure><div class="p-frame"><img src="assets/ent-reunion.jpg" alt="Photographies de paysages encadrées dans une salle de réunion" loading="lazy"></div><figcaption class="p-cap">Photographies encadrées, salle de réunion</figcaption></figure>
  <figure><div class="p-frame"><img src="assets/ent-lounge.jpg" alt="Série de photographies encadrées dans un espace d'accueil" loading="lazy"></div><figcaption class="p-cap">Série encadrée, espace d'accueil</figcaption></figure>
  <figure><div class="p-frame"><img src="assets/ent-oeuvre-situ.jpg" alt="Œuvre encadrée en situation dans un intérieur" loading="lazy"></div><figcaption class="p-cap">Œuvre encadrée en situation</figcaption></figure>
  <figure><div class="p-frame"><img src="assets/serie-portraits.jpg" alt="Portraits encadrés en série, prêts à la livraison" loading="lazy"></div><figcaption class="p-cap">Portraits encadrés en série, prêts à la livraison</figcaption></figure>
</div>
<h2 class="p-h2 reveal">Comment nous travaillons</h2>
{icon_row([
    ("ruler", "1. Le brief", "Nous cadrons ensemble les volumes, les délais, le lieu de pose et votre charte graphique. Chaque échange reste confidentiel pour les sièges et les institutions."),
    ("doc", "2. Le devis", "Quantités, baguettes, verre, fonds et pose, chiffrés ligne par ligne. Un e-mail avec les cotes et le lieu suffit à ouvrir le dossier."),
    ("frame", "3. La pose", "Sur site, dans un rayon d'environ 25 km autour de Luxembourg-Ville, plus loin pour les comptes suivis (Betzdorf par exemple)."),
])}
{faq_section("Questions entreprises", [
    ("Facturez-vous les sociétés et les institutions ?",
     "Oui. Nous établissons un devis puis une facture, avec un interlocuteur unique du premier échange jusqu'à la pose. Chaque chantier reste confidentiel, et nous adaptons le planning aux contraintes des halls, des musées et des sièges."),
    ("Intervenez-vous à Kirchberg et Howald ?",
     "Oui. Nous vous recevons à la boutique de Hollerich ; la pose se fait sur site dans un rayon d'environ 25 km, et au-delà pour les comptes suivis."),
    ("Gérez-vous les séries et les remplacements ?",
     "Oui. Portraits officiels, chambres d'hôtel, open spaces : même baguette, même verre, pièces de rechange possibles."),
])}
<div class="p-note reveal"><p>Nous intervenons sur rendez-vous à Luxembourg-Ville, Hollerich et dans un rayon de 25 km. Pour un projet institutionnel : devis, confidentialité, planning.</p></div>
<div class="p-cta reveal">{btn_orange("Demander un devis institutionnel", "contact.html")} {btn_plain("Voir la galerie", "notre-galerie.html")} {btn_plain("Grands formats", "encadrement-grand-format.html")}</div>
</div></section>'''

# ================= PARTENAIRES =================
PARTNERS = [
    ("img", "logo-larson-juhl.svg", "Larson-Juhl", "Moulures d'encadrement",
     "Des moulures d'exception, des bois naturels aux finitions dorées, pour nos encadrements sur mesure."),
    ("img", "logo-nielsen.svg", "Nielsen Design", "Cadres et baguettes",
     "Le fabricant allemand de cadres en aluminium et en bois, certifiés FSC®. Nous sommes revendeur Nielsen à Luxembourg : configurateur en ligne et Click & Collect à la boutique."),
    ("img", "logo-cinabre.png", "Cinabre Gallery", "Objets d'art en bronze · Paris",
     "Objets d'art, luminaires et miroirs en bronze, créés à Paris selon le savoir-faire de la fonderie."),
]


def partner_cards(items):
    cards = []
    for kind, mark, name, tag, txt in items:
        if kind == "img":
            logo = f'<img class="partner-card__logo" src="assets/logos/{mark}" alt="{e(name)}" loading="lazy">'
        else:
            initials = "".join(w[0] for w in name.replace("-", " ").split()[:2]).upper()
            logo = f'<span class="partner-card__mono" aria-hidden="true">{e(initials)}</span>'
        cards.append(
            f'<article class="partner-card reveal"><div class="partner-card__mark">{logo}</div>'
            f'<h3>{e(name)}</h3><p class="partner-card__tag">{e(tag)}</p><p>{e(txt)}</p></article>')
    return f'<div class="partner-grid">{"".join(cards)}</div>'


partners_block = f"""<div id="partenaires" class="hist-partners">
<h2 class="p-h2 reveal">Nos partenaires</h2>
<p class="p-sub reveal">Les maisons avec lesquelles nous travaillons au quotidien, pour les cadres, les moulures et les œuvres.</p>
{partner_cards(PARTNERS)}
</div>"""
hist_body = hist_body.replace('<div class="hist-end">', partners_block + '\n<div class="hist-end">', 1)

# ================= GALERIE =================
REAL_ITEMS = [(f"assets/gal-{i:02d}.jpg", cap) for i, cap in [
    (1, "Illustration contemporaine · cadre vert"),
    (4, "Inspiration aquarelle"),
    (10, "Galerie privée : caisse américaine, tous styles, tous budgets"),
    (6, "Aquarelle · cadre rose et passe-partout"),
    (7, "Lithographie · cadre noir et passe-partout"),
    (9, "Peinture · cadre bleu"),
    (11, "Peinture en situation · cadre bois"),
    (12, "Affiche · cadre chêne"),
    (13, "Série photographique · accrochage en grille"),
    (14, "Portrait · cadre doré à l'ancienne"),
    (15, "Tirage photo et encadrement passe-partout avec verre True Color protection UV"),
    (17, "Œuvre flottante · double cadre"),
    (18, "Paysage · cadre baroque"),
    (19, "Souvenirs de voyage : batik, œuvre sur tissu"),
    (21, "Photographie ancienne · cadre ovale doré"),
    (22, "Sérigraphie limitée"),
    (23, "Estampe · cadre noir et passe-partout"),
]] + [(f"assets/real-{i:02d}.jpg", cap) for i, cap in [
    (1, "Illustration · caisse noire et passe-partout"),
    (2, "Dessin graphique · cadre noir"),
    (3, "Sculpture en volume · caisse sur fond noir"),
    (4, "Objets précieux · fond velours, cadre doré"),
    (5, "Photographie grand format · cadre noir"),
    (6, "Pastel · cadre double et plexi"),
    (7, "Portraits anciens · triptyque"),
    (8, "Gravure ancienne · cadre bois"),
    (9, "Œuvre sur papier · cadre or"),
    (10, "Dessin au trait · cadre noir flottant"),
]]
EXPO_ITEMS = [
    ("assets/expo-01.jpg", "Paysage urbain · huile sur toile"),
    ("assets/gal-03.jpg", "Pop-art · technique mixte"),
    ("assets/expo-02.jpg", "Peinture figurative · caisse plexi"),
    ("assets/gal-16.jpg", "Accrochage d'exposition · trois toiles"),
    ("assets/gal-02.jpg", "Portrait · street-art"),
    ("assets/expo-03.jpg", "Venise · huile encadrée"),
    ("assets/gal-05.jpg", "Street-art · pièce unique"),
    ("assets/gal-08.jpg", "Peinture figurative"),
]
GAL_ITEMS = REAL_ITEMS + EXPO_ITEMS


def _img_size(path):
    """Largeur, hauteur d'un JPEG (lecture du marqueur SOF, sans dépendance)."""
    import struct
    with open(os.path.join(OUT, path), "rb") as fh:
        data = fh.read()
    i = 2
    while i < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            h, w = struct.unpack(">HH", data[i + 5:i + 9])
            return w, h
        i += 2 + struct.unpack(">H", data[i + 2:i + 4])[0]
    return 1, 1


def _orient(src):
    w, h = _img_size(src)
    return "l" if w > h * 1.1 else "p"


def _rows_by_orientation(items, cols=3):
    """Regroupe les images par orientation pour que chaque rangée de 3 soit homogène."""
    p = [it for it in items if _orient(it[0]) == "p"]
    l = [it for it in items if _orient(it[0]) == "l"]
    out = []
    while len(p) >= cols or len(l) >= cols:
        if len(p) >= cols:
            out += p[:cols]; p = p[cols:]
        if len(l) >= cols:
            out += l[:cols]; l = l[cols:]
    return out + p + l


def gal_grid(items, eager_n=0):
    items = _rows_by_orientation(items)
    kinds = [_orient(s) for s, _ in items]
    for r in range(0, len(kinds), 3):
        if len(set(kinds[r:r + 3])) > 1:
            kinds[r:r + 3] = ["q"] * len(kinds[r:r + 3])
    cells = "".join(
        f'<figure class="g-cell g-cell--{kinds[i]} reveal"><div class="g-frame"><img src="{src}" '
        f'alt="{e(cap)}" loading="{"eager" if i < eager_n else "lazy"}"></div>'
        f'<figcaption class="g-cap">{e(cap)}</figcaption></figure>'
        for i, (src, cap) in enumerate(items))
    return f'<div class="g-grid">{cells}</div>'


galerie_body = f'''<section id="gal" class="section"><div class="p-w">
{content_hero("Notre galerie", "Réalisations et expo-vente",
"<p>Deux façons de découvrir notre travail : les œuvres que nos clients nous ont confiées pour l'encadrement, et les créations d'artistes et d'artisans d'art exposées à la boutique et proposées à la vente.</p>",
"", "", solo=True)}
<nav class="g-jump reveal" aria-label="Rubriques de la galerie"><a href="#realisations">Nos réalisations</a><a href="#expo-vente">Expo-vente</a></nav>
</div></section>
<section id="realisations" class="section section--flush"><div class="p-w">
<h2 class="p-h2 reveal">Nos réalisations</h2>
<p class="p-sub reveal">Tableaux, œuvres sur papier, photographies et objets : une sélection d'encadrements réalisés sur mesure pour nos clients.</p>
{gal_grid(REAL_ITEMS, eager_n=3)}
</div></section>
<section id="expo-vente" class="section section--alt"><div class="p-w">
<h2 class="p-h2 reveal">Expo-vente</h2>
<p class="p-sub reveal">Peintures, œuvres sur papier et créations d'artisans d'art exposées à la boutique et proposées à la vente. Prix et disponibilité sur demande, la sélection change au fil des expositions.</p>
{gal_grid(EXPO_ITEMS)}
<div class="g-cta reveal">{btn_orange("Prendre rendez-vous", "contact.html#rdv")} {btn_plain("Demander un prix", "mailto:contact@artcadres.lu", arrow=False)}</div>
</div></section>'''

# ================= CONTACT =================
contact_body = f'''<section id="contact" class="section"><div class="p-w">
<div class="c-grid reveal-in">
  <div>
    <span class="p-eyebrow">Nous trouver</span>
    <h1 class="p-h1">Contact · Art'Cadres Luxembourg</h1>
    <div class="c-lead"><p>Que vous veniez pour un cadre, une restauration ou un projet d'entreprise, tout commence au même endroit : notre boutique de Hollerich, à Luxembourg-Ville. Kathia se déplace aussi à domicile pour vous conseiller et pour installer vos œuvres.</p></div>
    <div class="c-info">
      <div class="c-row"><p class="c-lab">Téléphone</p><div class="c-val"><p><a href="tel:+35227849488" style="color:var(--accent);text-decoration:none">+352 27 84 94 88</a></p></div></div>
      <div class="c-row"><p class="c-lab">E-mail</p><div class="c-val"><p><a href="mailto:contact@artcadres.lu" style="color:var(--accent);text-decoration:none">contact@artcadres.lu</a></p></div></div>
      <div class="c-row"><p class="c-lab">Adresse</p><div class="c-val"><p>2 bis rue de la toison d'or<br>L-2342 Luxembourg (Hollerich)</p></div></div>
      <div class="c-row"><p class="c-lab">Horaires</p><div class="c-val"><p>Mercredi au samedi<br>de 10 h à 18 h</p></div></div>
      <div class="c-row"><p class="c-lab">Accès</p><div class="c-val"><p>Parking à 50 m de la boutique</p></div></div>
      <div class="c-row"><p class="c-lab">À domicile</p><div class="c-val"><p>Conseil et installation chez vous, sur rendez-vous</p></div></div>
    </div>
    <div class="c-book">{btn_orange("Réserver un rendez-vous" if CAL_LINK else "Prendre rendez-vous", "#rdv")} {btn_plain("Écrire un e-mail", "mailto:contact@artcadres.lu", arrow=False)}</div>
    <div class="c-note"><p>Nous répondons sous 48 h ouvrées. Le rendez-vous est conseillé pour votre confort, mais il n'est pas obligatoire. Appelez-nous ou écrivez-nous. Merci d'indiquer le format de l'œuvre si vous le connaissez déjà, ainsi que s'il s'agit d'un encadrement, d'une restauration ou d'un projet d'entreprise.</p></div>
  </div>
  <aside class="c-kathia">
    <figure>
      <div class="p-frame"><img src="assets/boutique-kathia.jpg" alt="Kathia Neumann dans la boutique Art'Cadres à Hollerich" width="1000" height="1250" loading="eager" draggable="false"></div>
      <figcaption>
        <h3>Kathia Neumann</h3>
        <p class="c-founder__role">Fondatrice · Encadreur d'art</p>
        <p>Depuis plus de 30 ans, Kathia Neumann met son savoir-faire au service des œuvres, des particuliers et des institutions.</p>
        <p>Installée au Luxembourg, elle accompagne chaque projet avec une approche artisanale, exigeante et personnalisée.</p>
        <p>Pour bénéficier pleinement de ses conseils et de son expertise, il est préférable de prendre rendez-vous. Elle peut également se déplacer à domicile afin de conseiller au mieux le choix de l'encadrement, en tenant compte de l'œuvre, de la lumière et de votre intérieur.</p>
      </figcaption>
    </figure>
  </aside>
</div>
<div class="c-zone reveal">
  <h2 class="p-h2">Luxembourg-Ville, Hollerich, Howald</h2>
  <p>La boutique est à Hollerich : 2 bis rue de la toison d'or, L-2342. Parking à 50 m. Rendez-vous du mercredi au samedi, 10 h à 18 h. Conseil et installation à domicile, pose des grands formats dans un rayon d'environ 25 km.</p>
</div>
<div class="c-map reveal">
  <iframe title="Carte Art'Cadres Luxembourg, Hollerich" data-consent-src="https://maps.google.com/maps?q=2+bis+rue+de+la+toison+d%27or,+L-2342+Luxembourg&amp;hl=fr&amp;z=16&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
  <div class="c-map__gate"><p>La carte Google Maps dépose des cookies.</p><button type="button" class="btn2" data-consent-one>Afficher la carte</button></div>
</div>
</div></section>'''

# ---- Réservation en ligne (cal.com) ----
# CAL_LINK = "utilisateur/type-de-rendez-vous" du compte cal.com (ex. "artcadres/rendez-vous").
# Vide : carte d'attente (téléphone / e-mail). Rempli : le calendrier cal.com s'affiche,
# aux couleurs du site. On peut aussi tester sans toucher au fichier : CAL_LINK=... python3 build.py
CAL_BRAND = "#c15715"
if CAL_LINK:
    cal_cfg = json.dumps({"layout": "month_view", "theme": "light"})
    cal_ui = json.dumps({
        "theme": "light", "hideEventTypeDetails": False, "layout": "month_view",
        "cssVarsPerTheme": {"light": {"cal-brand": CAL_BRAND, "cal-brand-emphasis": "#a8480f",
                                      "cal-text": "#191919", "cal-text-emphasis": "#191919",
                                      "cal-bg": "#ffffff", "cal-bg-muted": "#fbf8f2",
                                      "cal-bg-subtle": "#f4f0e9", "cal-bg-emphasis": "#ebe4d8",
                                      "cal-border": "#e8e2d8", "cal-border-subtle": "#efe9e0"}},
    })
    rdv_embed = f"""<div class="rdv-embed reveal"><div id="cal-rdv" class="rdv-embed__cal"></div>
  <noscript><p class="rdv-embed__nojs"><a href="https://cal.com/{CAL_LINK}">Ouvrir le calendrier de réservation</a></p></noscript></div>
<div class="c-map__gate"><p>Le calendrier de réservation dépose des cookies.</p><button type="button" class="btn2" data-consent-one>Afficher le calendrier</button></div>
<script>
window.acLoadCal = function () {{
(function (C, A, L) {{ var p = function (a, ar) {{ a.q.push(ar); }}; var d = C.document; C.Cal = C.Cal || function () {{ var cal = C.Cal; var ar = arguments; if (!cal.loaded) {{ cal.ns = {{}}; cal.q = cal.q || []; d.head.appendChild(d.createElement("script")).src = A; cal.loaded = true; }} if (ar[0] === L) {{ var api = function () {{ p(api, arguments); }}; var namespace = ar[1]; api.q = api.q || []; if (typeof namespace === "string") {{ cal.ns[namespace] = cal.ns[namespace] || api; p(cal.ns[namespace], ar); p(cal, ["initNamespace", namespace]); }} else p(cal, ar); return; }} p(cal, ar); }}; }})(window, "https://app.cal.com/embed/embed.js", "init");
Cal("init", "rdv", {{ origin: "https://app.cal.com" }});
Cal.ns.rdv("inline", {{ elementOrSelector: "#cal-rdv", calLink: {json.dumps(CAL_LINK)}, config: {cal_cfg} }});
Cal.ns.rdv("ui", {cal_ui});
}};
</script>"""
else:
    rdv_embed = f'''<div class="rdv-card reveal">
    <div class="rdv-card__body">
      <p class="rdv-card__lab">Sur rendez-vous</p>
      <p class="rdv-card__hours">Mercredi au samedi · 10 h à 18 h</p>
      <p class="rdv-card__txt">La réservation en ligne arrive très bientôt. En attendant, un appel ou un e-mail suffit : nous fixons ensemble le moment qui vous convient, à la boutique ou chez vous. Parking à 50 m de la boutique.</p>
      <div class="rdv-card__btns">{btn_orange("Appeler la boutique", "tel:+35227849488")} {btn_plain("Écrire un e-mail", "mailto:contact@artcadres.lu", arrow=False)}</div>
    </div>
  </div>'''
rdv_section = f'''
<section id="rdv" class="section section--alt"><div class="p-w"><div class="rdv-grid">
<div class="rdv-head">
<span class="p-eyebrow">Rendez-vous en ligne</span>
<h2 class="p-h2">Réserver un rendez-vous</h2>
<p class="p-sub">Choisissez le moment qui vous arrange : un encadrement, une restauration, un tirage, ou simplement un conseil autour de votre œuvre. À la boutique de Hollerich, ou chez vous pour un conseil ou une installation.</p>
</div>
{rdv_embed}
</div></div></section>'''
contact_body = contact_body + rdv_section
accueil_body = accueil_body.replace('<section id="faq"', rdv_section.replace('class="section section--alt"', 'class="section section--alt"', 1) + '\n<section id="faq"', 1)

# ================= CONFIGURATEUR =================
CFG_URL = "https://nielsen.oxyz.studio/project/new/3b83739c106fa33d171be9a151d26ab9/app"
configurateur_body = f'''<section id="cfg">
<div class="cfg-inner">
  <div class="cfg-head reveal-in">
    <p class="cfg-eyebrow">Sur mesure, en ligne</p>
    <h1 class="cfg-title">Configurateur cadre en ligne · Luxembourg</h1>
    <p class="cfg-intro">Le configurateur Nielsen calcule un devis cadre en ligne pour les formats courants. Baguette, passe-partout, verre : le prix s'affiche tout de suite. Retrait Click &amp; Collect à Hollerich, selon les stocks disponibles.</p>
  </div>
  <div class="cfg-stage cfg-stage--crop reveal">
    <div class="cfg-skeleton" aria-hidden="true"></div>
    <iframe class="cfg-frame" src="{CFG_URL}" title="Configurateur d'encadrement sur mesure" loading="lazy" allow="clipboard-write; fullscreen" referrerpolicy="strict-origin-when-cross-origin" onload="var s=this.parentNode.querySelector('.cfg-skeleton'); if(s) s.style.display='none';"></iframe>
  </div>
  <p class="cfg-fallback">Le configurateur ne s'affiche pas ? <a href="{CFG_URL}" target="_blank" rel="noopener">Ouvrez-le dans un nouvel onglet</a>.</p>
  <div class="cfg-seo reveal">
    <h2>À qui s'adresse le devis en ligne</h2>
    <p>Pour les formats courants Nielsen, bois ou aluminium. Vous choisissez baguette, passe-partout et verre : le tarif s'affiche au fur et à mesure. Aucun engagement tant que vous ne validez pas.</p>
    <p>Click &amp; Collect à Hollerich, 2 bis rue de la toison d'or, selon les stocks disponibles. Pas d'envoi postal. Pose sur site dans un rayon de 25 km : à part, sur devis.</p>
  </div>
  <div class="cfg-seo reveal">
    <h2>Quand venir à la boutique</h2>
    <p>Le configurateur ne gère pas les objets, médailles, textiles, papiers fragiles ni les formats hors catalogue. Marie-Louise, caisse américaine, verre musée, restauration : rendez-vous à la boutique, du mercredi au samedi, 10 h à 18 h.</p>
    <p>Série d'entreprise ou pose monumentale : page institutions et page grands formats. Un montage muséal ou une pose s'ajoute sur devis.</p>
  </div>
  {faq_section("Questions configurateur", [
    ("Le prix affiché est-il le prix final ?",
     "Pour les options choisies dans le configurateur Nielsen, oui. Pose sur site, montage muséal, objet ou format hors catalogue s'ajoutent sur devis."),
    ("Livrez-vous à domicile ?",
     "Pas d'envoi postal : le Click & Collect se retire à la boutique de Hollerich. En revanche, Kathia peut venir chez vous pour conseiller et installer vos cadres, dans un rayon d'environ 25 km, sur devis."),
    ("Le configurateur voit-il mon œuvre ?",
     "Non. Le configurateur calcule un cadre. L'œuvre, son grain et son relief se regardent à la boutique."),
  ])}
  <div class="cfg-foot reveal">{btn_orange("Une question ? Contactez-nous", "contact.html")}</div>
</div>
</section>'''

# ================= GRANDS FORMATS =================
FAQ_GF = [
    ("Jusqu'à quelle taille encadrez-vous ?",
     "Jusqu'aux panneaux muraux de plusieurs mètres, du type installation Deloitte. Au-delà du catalogue Nielsen, tout se fait sur mesure : châssis, verre ou plexi, pose à deux."),
    ("La pose est-elle incluse ?",
     "La pose sur site se chiffre à part, dans un rayon d'environ 25 km, plus loin pour les comptes suivis. Un particulier collectionneur et une entreprise passent par le même planning."),
    ("Particuliers ou seulement les entreprises ?",
     "Les deux. La page institutions détaille nos références (Deloitte, Accor, SES, la Bibliothèque nationale du Luxembourg), mais cette page s'adresse tout autant aux artistes et aux collectionneurs."),
]
gf_body = f'''<section class="section"><div class="p-w">
{content_hero("Grands formats", "Encadrement grand format au Luxembourg",
"<p>Des médailles aux panneaux de plusieurs mètres : nous encadrons et installons sur site. Le grand format n'est pas un cadre agrandi. Il demande un châssis calculé, un verre ou un plexi adapté, et une pose à deux.</p>",
"assets/kathia-grand-format.jpg", "Kathia Neumann et un grand format", eager_img=True)}
{icon_row([("size", "De la médaille au mur entier", "Nous encadrons toutes les tailles, de la médaille au panneau de plusieurs mètres."), ("shield", "Nous venons chez vous", "Kathia se déplace à domicile pour vous conseiller et pour installer vos œuvres, dans un rayon d'environ 25 km autour de Luxembourg-Ville."), ("bag", "Pour les entreprises comme les particuliers", "Le même atelier et le même soin, avec un devis et un planning dédiés pour les chantiers.")])}
{content_story("Là où le configurateur s'arrête", [
    "Un cadre Nielsen se retire selon les stocks disponibles quand le format entre dans la grille. Un panneau de deux ou trois mètres, un triptyque, une photographie monumentale pour un hall : le configurateur s'arrête. Nous prenons les cotes sur place ou à la boutique, nous dessinons le montage, nous fabriquons, nous accrochons.",
    "Nous avons posé des panneaux muraux pour Deloitte, des grands formats in situ pour la Bibliothèque nationale, et des séries pour les hôtels Accor. Ces chantiers nous ont appris le rythme d'un siège, d'un hall ou d'une salle patrimoniale : discrétion, planning tenu, pièces de rechange prévues.",
    "Les particuliers et les artistes passent par la même table. Une toile hors norme, une photographie de voyage en très grand, une collection à accrocher d'un seul tenant : nous venons voir le mur. Howald, Kirchberg, Hollerich, et un rayon d'environ 25 km autour de Luxembourg-Ville.",
])}
<div class="p-list reveal">{content_list("Étude, fabrication, pose", [
    ("Relevé", "Nous relevons les cotes du mur et repérons les contraintes du lieu (spots, climatisation, vitrage). Des photos suffisent si vous ne pouvez pas vous déplacer tout de suite."),
    ("Montage", "Nous définissons le châssis, la baguette, le fond et le vitrage, verre ou plexi selon le poids. La dilatation d'un grand format n'a rien à voir avec celle d'un 40 × 50."),
    ("Pose", "La pose se fait à deux, sur rendez-vous. Nous facturons au nom de l'entreprise et gardons la confidentialité sur les chantiers de sièges."),
])}</div>
<h3 class="p-objh reveal">Du plus petit au plus grand</h3>
<div class="p-objs reveal">{gf_objs_html}</div>
{faq_section("Questions grands formats", FAQ_GF)}
<div class="p-cta reveal">{btn_orange("Demander un devis grand format", "contact.html")} {btn_plain("Institutions & entreprises", "institutions-entreprises.html")}</div>
</div></section>'''

# ================= GLOSSAIRE =================
GLOSS = [
    ("Passe-partout",
     "Carton percé qui entoure l'œuvre dans le cadre. En conservation, il est pH neutre (sans acide) pour ne pas jaunir le papier. La fenêtre se coupe au format du sujet, avec une marge choisie."),
    ("Marie-Louise",
     "Passe-partout haut de gamme, souvent biseauté. Le biseau crée une ombre et une profondeur autour du sujet. Montage traditionnel comme contemporain."),
    ("Caisse américaine",
     "Cadre dans lequel l'œuvre flotte, en léger retrait, sans passe-partout. Très demandée pour l'art contemporain et la photographie. L'œuvre ne touche pas le verre."),
    ("Rehausse",
     "Entretoise qui tient le verre au-dessus d'un sujet en volume (objet, médaille, textile). Sans rehausse, le verre écrase le relief."),
    ("Montage muséal",
     "Ensemble de choix de conservation : carton sans acide, charnières adaptées, verre anti-UV, parfois dos clos. Vise le temps long, pas l'effet décoratif seul."),
    ("Verre anti-reflet",
     "Verre traité pour atténuer les reflets d'une fenêtre ou d'un spot. Confort visuel. Le filtrage UV dépend de la gamme, ce n'est pas automatique."),
    ("Verre musée (museum)",
     "Verre de conservation : filtrage UV élevé (souvent jusqu'à 99 %) et reflets très faibles. Indiqué pour aquarelles, photographies, pièces à transmettre."),
    ("pH neutre / sans acide",
     "Qualité d'un carton qui ne dégage pas d'acide dans le temps. Un passe-partout bas de gamme jaunit et attaque le papier. Nous n'en posons pas sur une œuvre à conserver."),
    ("Baguette / moulure",
     "Le profil du cadre, en bois, en aluminium ou en pâte. L'atelier ajoute les moulures hors catalogue, y compris l'or."),
    ("Dorure à la feuille",
     "Pose de feuille d'or (apprêts, bol, brunissoir). Ce n'est pas une peinture métallisée. Cadres, miroirs, consoles, statues."),
    ("Click & Collect",
     "Commande Nielsen en ligne, retrait à la boutique de Hollerich, selon les stocks disponibles. Pas d'envoi postal."),
]
gloss_dl = "".join(
    f'<div class="gloss-item"><dt>{e(t)}</dt><dd>{e(d)}</dd></div>' for t, d in GLOSS)
gloss_body = f'''<section class="section"><div class="p-w">
{content_hero("Lexique", "Glossaire de l'encadrement",
"<p>Les mots que nous employons au quotidien, expliqués sans jargon inutile. Chaque définition renvoie au geste réel : cartons pH neutre, verre musée, dorure à la feuille.</p>",
"", "", solo=True)}
<dl class="gloss reveal">{gloss_dl}</dl>
<div class="p-cta reveal">{btn_orange("Prendre rendez-vous", "contact.html#rdv")} {btn_plain("Encadrement sur mesure", "encadrement-sur-mesure.html")} {btn_plain("Restauration", "dorures-restauration.html")}</div>
</div></section>'''

# ================= TIRAGE PHOTO =================
FAQ_TIRAGE = [
    ("Quelle résolution faut-il pour un grand format ?",
     "Idéalement 300 dpi au format final, et pas moins de 150 dpi pour un très grand tirage regardé à distance. Envoyez le fichier d'origine, sans compression ni capture d'écran. Nous vérifions la résolution avant d'imprimer : si le fichier est trop petit pour le format demandé, nous vous le disons."),
    ("Comment vous transmettre mes photos ?",
     "Sur clé USB, carte SD ou directement depuis votre téléphone à la boutique. Vous pouvez aussi les envoyer par e-mail à contact@artcadres.lu, ou par un service de transfert pour les fichiers lourds."),
    ("Pouvez-vous encadrer le tirage ?",
     "Oui, c'est tout l'intérêt de le faire chez nous : le tirage passe directement à l'encadrement, avec un passe-partout, un verre et une baguette choisis pour la photo."),
    ("Quels sont les tarifs ?",
     "Ils dépendent du format et du papier. Demandez-les à la boutique ou par e-mail : nous vous répondons avec un prix précis pour vos formats."),
]
tirage_body = f'''<section class="section"><div class="p-w">
{content_hero("Tirage photo", "Tirage et impression photo à Luxembourg",
"<p>Vos photos, du petit au grand format, imprimées avec une qualité professionnelle.</p><p>Apportez vos fichiers sur clé USB, carte SD ou téléphone, ou envoyez-les par e-mail : nous imprimons, et nous pouvons encadrer le tirage dans la foulée.</p>",
"assets/tirage-affiches.jpg", "Tirages photo et affiches prêts à encadrer", eager_img=True)}
{icon_row([
    ("photo", "Petits formats", "Du 10 × 15 au 20 × 30 cm, sur papier photo glacé. Planches pêle-mêle et panoramiques possibles."),
    ("size", "Grands formats", "Du 15 × 20 au 90 × 120 cm sur traceur Epson, papier satiné 260 g. Dimensions ajustables sur demande."),
    ("frame", "Du tirage au cadre", "Le tirage passe directement à l'encadrement : passe-partout, verre et baguette choisis pour la photo."),
])}
{compare_table("Papiers et formats",
    ["Gamme", "Formats", "Papier", "Pour quoi"],
    [
        ("Petits formats", "10 × 15 à 20 × 30 cm", "Papier photo glacé", "Souvenirs, albums, pêle-mêle"),
        ("Grands formats", "15 × 20 à 90 × 120 cm", "Papier satiné Epson 260 g", "Affiches, décoration, photos à encadrer"),
        ("Qualité galerie", "Sur demande", "Hahnemühle Photo Rag Baryta 315 g", "Tirages d'art, éditions limitées, expositions"),
    ])}
</div></section>
<section class="section section--alt"><div class="p-w">
{content_story("Du fichier au mur", [
    "Vous nous confiez vos fichiers, nous vérifions leur résolution et nous vous conseillons le format et le papier adaptés à l'usage : un souvenir à glisser dans un album n'a pas les mêmes besoins qu'une photographie de voyage à accrocher au salon.",
    "Pour les tirages les plus exigeants, nous proposons le papier Hahnemühle Photo Rag Baryta 315 g, sur devis. Et si la photo mérite un cadre, nous l'encadrons aussi : baguette, passe-partout sans acide et verre choisis pour la photo et pour le mur.",
])}
{strip(["assets/tirage-photos-1.jpg", "assets/tirage-photos-2.jpg", "assets/tirage-photos-3.jpg"], 3, ["Tirages petits formats", "Paysages et souvenirs de voyage", "Photos de famille"])}
{faq_section("Questions sur le tirage photo", FAQ_TIRAGE)}
<div class="p-endcta reveal"><h2>Une photo à imprimer ?</h2><p>Passez à la boutique avec vos fichiers ou envoyez-les par e-mail. Nous vous indiquons le format, le papier et le prix.</p><div class="p-cta">{btn_orange("Prendre rendez-vous", "contact.html#rdv")} {btn_plain("Envoyer mes fichiers", "mailto:contact@artcadres.lu", arrow=False)}</div></div>
</div></section>'''

# ================= CIMAISES =================
FAQ_CIMAISES = [
    ("Faut-il percer le mur à chaque nouvel accrochage ?",
     "Non. Le rail se pose une fois, au mur ou au plafond. Ensuite, vous déplacez les câbles et les crochets pour changer de tableau, de hauteur ou de composition, sans nouveau trou."),
    ("Quel poids une cimaise peut-elle porter ?",
     "Cela dépend du rail, du câble et du support. Nous dimensionnons l'installation selon vos œuvres, y compris pour les grands formats et les cadres lourds."),
    ("Installez-vous les cimaises ?",
     "Oui. Kathia se déplace à domicile ou dans vos bureaux pour conseiller l'emplacement et installer les cimaises. Devis sur demande."),
]
cimaises_body = f'''<section class="section"><div class="p-w">
{content_hero("Cimaises", "Cimaises et systèmes d'accrochage",
"<p>L'art de l'accroche. Nous fournissons et installons des cimaises STAS pour suspendre vos tableaux de façon sûre, flexible et élégante, presque invisible.</p><p>Vous changez l'accrochage quand vous le souhaitez, sans percer de nouveau trou.</p>",
"assets/cimaise-salon.jpg", "Tableaux suspendus à des cimaises dans un salon", eager_img=True)}
{icon_row([
    ("frame", "Au mur ou au plafond", "Rails discrets fixés au mur ou au plafond, câbles et crochets réglables en hauteur."),
    ("photo", "Éclairage intégré", "Certains rails se combinent avec un éclairage qui met les œuvres en lumière."),
    ("shield", "Pose à domicile", "Kathia se déplace pour conseiller l'emplacement et installer les cimaises chez vous ou dans vos bureaux."),
])}
{strip(["assets/cimaise-rail.jpg", "assets/cimaise-crochets.jpg", "assets/cimaise-cable.jpg"], 3, ["Rail discret le long du plafond", "Crochets réglables sur câble", "Câble presque invisible"])}
</div></section>
<section class="section section--alt"><div class="p-w">
{content_story("Pourquoi une cimaise", [
    "Une cimaise permet de composer un mur et de le faire vivre : une nouvelle œuvre, une exposition de photos de famille, une série que vous réorganisez au fil des saisons. Le mur reste intact, les cadres restent droits.",
    "C'est aussi la solution des galeries, des bureaux et des lieux recevant du public : l'accrochage se modifie en quelques minutes, sans outil, et la charge est répartie sur le rail plutôt que sur un clou.",
])}
{faq_section("Questions sur les cimaises", FAQ_CIMAISES)}
<div class="p-endcta reveal"><h2>Un mur à équiper ?</h2><p>Devis sur demande. Nous venons voir le mur, nous vous conseillons et nous installons.</p><div class="p-cta">{btn_orange("Prendre rendez-vous", "contact.html#rdv")} {btn_plain("Demander un devis", "mailto:contact@artcadres.lu", arrow=False)}</div></div>
</div></section>'''

# ================= ÉCRITURE =================
INDEX_LD = schema_local() + "\n  " + schema_faq(FAQ_HOME)
CONTACT_LD = schema_local() + "\n  " + schema_contact_page()
INST_LD = (
    schema_institutions_page() + "\n  "
    + schema_service(
        "Encadrement institutions et entreprises",
        "Encadrement B2B, grands formats et pose sur site au Luxembourg. Deloitte, Accor, SES, Bibliothèque nationale du Luxembourg.",
        "institutions-entreprises.html",
    )
)
MESURE_LD = schema_service(
    "Encadrement sur mesure",
    "Encadrement d'art sur mesure à Luxembourg : Marie-Louise, caisse américaine, rehausse, objets et grands formats. Boutique à Hollerich.",
    "encadrement-sur-mesure.html",
) + "\n  " + schema_faq(FAQ_MESURE)
STANDARD_LD = schema_service(
    "Cadres Nielsen",
    "Cadres standards Nielsen bois et aluminium à Luxembourg. FSC, fabriqués en Allemagne. Click & Collect à Hollerich.",
    "encadrement-standard.html",
) + "\n  " + schema_faq(FAQ_STANDARD)
DORURES_LD = schema_service(
    "Restauration de tableaux et dorure",
    "Restauration de tableaux et dorure à la feuille à Luxembourg. Diagnostic en boutique, interventions réversibles.",
    "dorures-restauration.html",
) + "\n  " + schema_faq(FAQ_DORURES)
CFG_LD = schema_service(
    "Devis cadre en ligne Nielsen",
    "Configurateur d'encadrement sur mesure : baguette Nielsen, passe-partout, verre. Prix calculé en direct, retrait Click & Collect à Hollerich.",
    "configurateur.html",
)
GAL_LD = schema_images(GAL_ITEMS)
TIRAGE_LD = schema_service(
    "Tirage et impression photo",
    "Tirage photo petits et grands formats à Luxembourg : papier glacé, satiné Epson 260 g, Hahnemühle Photo Rag Baryta. Encadrement du tirage.",
    "tirage-photo.html",
) + "\n  " + schema_faq(FAQ_TIRAGE)
CIMAISES_LD = schema_service(
    "Cimaises et systèmes d'accrochage",
    "Fourniture et pose de cimaises STAS à Luxembourg : rails au mur ou au plafond, éclairage intégré, pose à domicile.",
    "cimaises.html",
) + "\n  " + schema_faq(FAQ_CIMAISES)
GF_LD = schema_service(
    "Encadrement grand format",
    "Encadrement et pose de grands formats au Luxembourg : panneaux muraux, triptyques, collections. Pose sur site.",
    "encadrement-grand-format.html",
) + "\n  " + schema_faq(FAQ_GF)

PAGES = [
    ("index.html", "Encadreur d'art à Luxembourg · Art'Cadres",
     "Encadreur d'art à Hollerich : sur mesure, cadres Nielsen, dorure, restauration de tableaux. Institutions Deloitte, Accor, SES. Devis en ligne.",
     accueil_body, "index.html", None, INDEX_LD),
    ("institutions-entreprises.html", "Encadrement entreprises Luxembourg · Art'Cadres",
     "Encadrement B2B au Luxembourg : Deloitte, Accor, SES, Bibliothèque nationale du Luxembourg. Grands formats et installation sur site.",
     institutions_body, "institutions-entreprises.html", SITE_URL + "/assets/histoire-atelier-2.jpg", INST_LD),
    ("notre-histoire.html", "Notre histoire : un savoir-faire depuis 1972 · Art'Cadres",
     "Art'Cadres Luxembourg perpétue un savoir-faire d'encadrement né en 1972 : sur mesure, restauration, dorure et galerie d'art à Hollerich.",
     hist_body, "notre-histoire.html", None, None),
    ("encadrement-sur-mesure.html", "Encadrement sur mesure Luxembourg · Art'Cadres",
     "Encadrement d'art sur mesure à Luxembourg : Marie-Louise, caisse américaine, rehausse, objets et grands formats. Boutique à Hollerich.",
     mesure_body, "encadrement-sur-mesure.html", None, MESURE_LD),
    ("encadrement-standard.html", "Cadres Nielsen Luxembourg · Art'Cadres",
     "Cadres standards Nielsen bois et aluminium à Luxembourg. FSC, fabriqués en Allemagne. Devis instantané et retrait à Hollerich selon les stocks.",
     standard_body, "encadrement-standard.html", None, STANDARD_LD),
    ("dorures-restauration.html", "Restauration tableau Luxembourg · Art'Cadres",
     "Restauration de tableaux et dorure à la feuille à Luxembourg. Diagnostic en boutique, patrimoine familial.",
     dorures_body, "dorures-restauration.html", None, DORURES_LD),
    ("notre-galerie.html", "Galerie d'art encadrée Luxembourg · Art'Cadres",
     "Galerie Art'Cadres Luxembourg : œuvres encadrées sur mesure, pop-art, photographies et pièces de collection.",
     galerie_body, "notre-galerie.html", SITE_URL + "/assets/gal-01.jpg", GAL_LD),
    ("encadrement-grand-format.html", "Encadrement grand format Luxembourg · Art'Cadres",
     "Encadrement grand format à Luxembourg : panneaux muraux, pose sur site, particuliers et institutions. Pose sur site.",
     gf_body, "encadrement-grand-format.html", SITE_URL + "/assets/kathia-grand-format.jpg", GF_LD),
    ("glossaire-encadrement.html", "Glossaire de l'encadrement · Art'Cadres Luxembourg",
     "Passe-partout, Marie-Louise, caisse américaine, verre musée, dorure à la feuille : le lexique de l'encadrement Art'Cadres.",
     gloss_body, "glossaire-encadrement.html", None, None),
    ("contact.html", "Contact Hollerich · Art'Cadres Luxembourg",
     "Contactez Art'Cadres : 2 bis rue de la toison d'or, L-2342 Luxembourg. Tél. +352 27 84 94 88. Rendez-vous avec Kathia Neumann.",
     contact_body, "contact.html", SITE_URL + "/assets/kathia-portrait.jpg", CONTACT_LD),
    ("configurateur.html", "Devis cadre en ligne Luxembourg · Art'Cadres",
     "Composez votre cadre sur mesure en ligne : baguette Nielsen, passe-partout, verre. Prix en direct, retrait Click & Collect à Hollerich.",
     configurateur_body, "configurateur.html", None, CFG_LD),
]
PAGES.extend([
    ("tirage-photo.html", "Tirage photo Luxembourg · Art'Cadres",
     "Tirage et impression photo à Luxembourg, du 10 × 15 au 90 × 120 cm : papier glacé, satiné Epson, Hahnemühle Baryta. Encadrement du tirage.",
     tirage_body, "tirage-photo.html", SITE_URL + "/assets/tirage-affiches.jpg", TIRAGE_LD),
    ("cimaises.html", "Cimaises et accrochage de tableaux Luxembourg · Art'Cadres",
     "Cimaises STAS au mur ou au plafond, éclairage intégré, pose à domicile à Luxembourg. Accrochez vos tableaux sans percer.",
     cimaises_body, "cimaises.html", SITE_URL + "/assets/cimaise-salon.jpg", CIMAISES_LD),
])
PAGES.extend([
    legal_page("mentions-legales.html", "Mentions légales",
               "Informations légales du site Art'Cadres Luxembourg.", "mentions-legales.html"),
    legal_page("conditions-generales-de-vente.html", "CGV / CGU",
               "Conditions générales de vente et d'utilisation Art'Cadres Luxembourg.",
               "conditions-generales-de-vente.html"),
    legal_page("politique-de-confidentialite.html", "Politique de confidentialité",
               "Politique de confidentialité et protection des données Art'Cadres Luxembourg.",
               "politique-de-confidentialite.html"),
    legal_page("politique-des-cookies.html", "Politique des cookies",
               "Politique des cookies Art'Cadres Luxembourg.", "politique-des-cookies.html"),
])

PAGE_URLS = []

for entry in PAGES:
    if len(entry) == 4:
        fname, title, desc, body = entry
        active, og_image, json_ld = fname, None, ""
    else:
        fname, title, desc, body, active, og_image, json_ld = entry
        if json_ld is None:
            json_ld = ""
    extra = ""
    if fname == "index.html":
        extra = '<link rel="preload" as="image" href="assets/boutique-kathia.jpg">'
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(page(title, desc, body, active, extra, og_image=og_image, json_ld=json_ld))
    print("écrit :", fname)
    PAGE_URLS.append(fname)

# luxe.html : version sombre "cachée" de l'accueil (non indexée, hors nav et sitemap)
luxe_html = page(
    "Art'Cadres Luxembourg · Édition confidentielle",
    "Version sombre de présentation, réservée à un usage confidentiel.",
    accueil_body, "index.html",
    '<link rel="preload" as="image" href="assets/boutique-kathia.jpg">',
    og_image=None, json_ld="", body_class="theme-dark", noindex=True,
).replace("assets/logo-artcadres-fonce.svg", "assets/logo-artcadres-blanc.svg")
with open(os.path.join(OUT, "luxe.html"), "w", encoding="utf-8") as f:
    f.write(luxe_html)
print("écrit : luxe.html (caché)")

# sitemap.xml
today = date.today().isoformat()
urls_xml = "".join(
    f"  <url><loc>{SITE_URL}/{'' if u == 'index.html' else u}</loc>"
    f"<lastmod>{today}</lastmod><changefreq>monthly</changefreq>"
    f"<priority>{'1.0' if u == 'index.html' else '0.8'}</priority></url>\n"
    for u in PAGE_URLS)
with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls_xml}</urlset>\n')
print("écrit : sitemap.xml")

with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
    f.write(
        "User-agent: *\nAllow: /\n"
        "User-agent: GPTBot\nAllow: /\n"
        "User-agent: ClaudeBot\nAllow: /\n"
        "User-agent: PerplexityBot\nAllow: /\n"
        "User-agent: Google-Extended\nAllow: /\n"
        f"Sitemap: {SITE_URL}/sitemap.xml\n"
    )
print("écrit : robots.txt")

with open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8") as f:
    f.write(f"""# Art'Cadres Luxembourg
> Encadreur d'art à Luxembourg (Hollerich). Un savoir-faire depuis 1972.

## Pages principales
- {SITE_URL}/ : Encadreur d'art, institutions, grands formats
- {SITE_URL}/institutions-entreprises.html : B2B Deloitte, Accor, SES, BNL
- {SITE_URL}/encadrement-sur-mesure.html : Sur mesure artisanal
- {SITE_URL}/encadrement-standard.html : Cadres Nielsen
- {SITE_URL}/dorures-restauration.html : restauration & dorure de tableaux
- {SITE_URL}/encadrement-grand-format.html : Grands formats et pose sur site
- {SITE_URL}/glossaire-encadrement.html : Lexique (passe-partout, Marie-Louise, verre musée)
- {SITE_URL}/notre-galerie.html : Galerie et réalisations
- {SITE_URL}/notre-histoire.html : savoir-faire depuis 1972, partenaires Larson-Juhl, Nielsen, Cinabre Gallery
- {SITE_URL}/tirage-photo.html : Tirage et impression photo
- {SITE_URL}/cimaises.html : Cimaises et accrochage, pose à domicile
- {SITE_URL}/configurateur.html : Devis en ligne Nielsen
- {SITE_URL}/contact.html : Rendez-vous, boutique à Hollerich (parking à 50 m), conseil à domicile

## Contact
contact@artcadres.lu · +352 27 84 94 88
2 bis rue de la toison d'or, L-2342 Luxembourg
""")
print("écrit : llms.txt")

open(os.path.join(OUT, ".nojekyll"), "w").close()
print("écrit : .nojekyll")

INDEXNOW_KEY = "e8c4a91b7d2f46c0a3e5b8d1f6a9c247"
with open(os.path.join(OUT, INDEXNOW_KEY + ".txt"), "w", encoding="utf-8") as f:
    f.write(INDEXNOW_KEY)
print("écrit :", INDEXNOW_KEY + ".txt")

err404 = page(
    "Page introuvable · Art'Cadres Luxembourg",
    "Cette page n'existe pas. Retour à l'accueil Art'Cadres Luxembourg.",
    '''<section class="section"><div class="p-w">
<span class="p-eyebrow">Erreur 404</span>
<h1 class="p-h1">Cette page n'existe pas</h1>
<div class="p-lead"><p>Le lien est ancien, ou l'adresse a changé. La boutique est toujours à Hollerich : encadrement, restauration, Nielsen, rendez-vous.</p></div>
<div class="p-cta reveal">'''
    + btn_orange("Prendre rendez-vous", "contact.html#rdv")
    + " "
    + btn_plain("Retour à l'accueil", "index.html")
    + "</div></div></section>",
    "404.html",
)
err404 = err404.replace('content="index, follow"', 'content="noindex, follow"', 1)
err404 = _re.sub(r'\n  <link rel="canonical"[^>]*>', '', err404, count=1)
with open(os.path.join(OUT, "404.html"), "w", encoding="utf-8") as f:
    f.write(err404)
print("écrit : 404.html")

with open(os.path.join(OUT, "partenaires.html"), "w", encoding="utf-8") as f:
    f.write(f'''<!DOCTYPE html>
<html lang="fr-LU">
<head>
  <meta charset="utf-8">
  <meta name="robots" content="noindex, follow">
  <link rel="canonical" href="{SITE_URL}/notre-histoire.html">
  <meta http-equiv="refresh" content="0;url=notre-histoire.html#partenaires">
  <title>Partenaires · Art'Cadres Luxembourg</title>
  <script>location.replace("notre-histoire.html#partenaires");</script>
</head>
<body>
  <p><a href="notre-histoire.html#partenaires">Nos partenaires se trouvent sur Notre histoire.</a></p>
</body>
</html>
''')
print("écrit : partenaires.html (redirection)")

print("OK,", len(PAGES), "pages générées + 404.")
