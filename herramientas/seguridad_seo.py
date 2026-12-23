#!/usr/bin/env python3
"""Ajustes de seguridad y SEO sobre las páginas ya generadas (se puede ejecutar varias veces).

Uso, desde la raíz de la web:  python3 herramientas/seguridad_seo.py
"""
import glob, json, re, datetime

SITE = "https://www.efectomariposaclean.es/"
V = "20261227"
CSP = ("default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; "
       "font-src 'self'; media-src 'self'; connect-src 'self' https://script.google.com https://script.googleusercontent.com https://eu.i.posthog.com; "
       "object-src 'none'; base-uri 'self'; form-action 'self'; upgrade-insecure-requests")
SEC_META = (f'<meta http-equiv="Content-Security-Policy" content="{CSP}">\n'
            '<meta name="referrer" content="strict-origin-when-cross-origin">\n')

def business(d):
    d.update({
        "@type": "LocalBusiness", "@id": SITE + "#negocio",
        "logo": SITE + "img/logo.webp", "image": [SITE + "img/compartir.jpg", SITE + "img/portada.webp"],
        "address": {"@type": "PostalAddress", "addressLocality": "San Martín de la Vega", "postalCode": "28330",
                    "addressRegion": "Comunidad de Madrid", "addressCountry": "ES"},
        "geo": {"@type": "GeoCoordinates", "latitude": 40.208, "longitude": -3.571},
        "founder": {"@type": "Person", "name": "Enrique Hidalgo Piqueras"},
        "paymentAccepted": "Bizum, transferencia",
        "currenciesAccepted": "EUR",
        "knowsAbout": ["limpieza de autocaravanas", "limpieza de campers", "limpieza de caravanas",
                       "limpieza de tapicerías", "tratamiento de ozono", "limpieza de flotas", "limpieza de cabezas tractoras"],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Limpiezas", "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Limpieza interior de autocaravana, camper o caravana"},
             "priceSpecification": {"@type": "PriceSpecification", "minPrice": 149, "priceCurrency": "EUR", "valueAddedTaxIncluded": True}},
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Limpieza exterior de autocaravana, camper o caravana"}},
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Tratamiento de ozono"}},
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Limpieza de tapicerías"}},
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Bonos anuales de mantenimiento"}},
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Limpieza de coches y SUV"}}]}})
    return d

def fix(f):
    s = open(f, encoding="utf-8").read(); o = s
    # 1) letras desde la propia web (más rápido y sin enviar datos a Google)
    s = s.replace('<link rel="preconnect" href="https://fonts.googleapis.com">\n', '')
    s = re.sub(r'<link href="https://fonts.googleapis.com/css2[^"]*" rel="stylesheet">',
               f'<link rel="stylesheet" href="css/fonts.css?v={V}">', s)
    # 2) política de seguridad y de referencias
    s = re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>\n<meta name="referrer"[^>]*>\n', '', s)
    s = s.replace('<meta charset="utf-8">\n', '<meta charset="utf-8">\n' + SEC_META, 1)
    # 3) imagen para compartir y tarjeta grande
    s = s.replace(SITE + 'img/banner.webp', SITE + 'img/compartir.jpg')
    if 'og:image:width' not in s:
        s = s.replace(f'content="{SITE}img/compartir.jpg">', f'content="{SITE}img/compartir.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">', 1)
    if 'og:url' not in s:
        m = re.search(r'<link rel="canonical" href="([^"]*)">', s)
        if m: s = s.replace(m.group(0), m.group(0) + f'<meta property="og:url" content="{m.group(1)}"><meta property="og:site_name" content="Efecto Mariposa Clean">', 1)
    # 4) ficha de negocio completa
    def ld(m):
        try: d = json.loads(m.group(1))
        except Exception: return m.group(0)
        if d.get("@type") == "LocalBusiness": d = business(d)
        return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>'
    s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', ld, s, flags=re.S)
    # 5) enlace al aviso legal en el pie
    if 'aviso-legal.html' not in s:
        s = s.replace('<a href="privacidad.html" style="display:inline">Privacidad</a>',
                      '<a href="privacidad.html" style="display:inline">Privacidad</a> · <a href="aviso-legal.html" style="display:inline">Aviso legal y cookies</a>')
    # 6) la página de error no se indexa
    if f.endswith('404.html') and 'noindex' not in s:
        s = s.replace('<meta charset="utf-8">\n', '<meta charset="utf-8">\n<meta name="robots" content="noindex">\n', 1)
    # 7) vídeo de portada: no se descarga hasta saber si conviene (v2.js lo arranca)
    s = s.replace('<video class="x-hvid" autoplay muted loop playsinline preload="auto"', '<video class="x-hvid" muted loop playsinline preload="none" data-auto')
    # 8) versión de estilos y scripts para que se recarguen
    s = re.sub(r'(css/(?:site|v2)\.css|js/(?:site|v2)\.js)\?v=[0-9a-z]+', lambda m: m.group(1) + '?v=' + V, s)
    if s != o: open(f, "w", encoding="utf-8").write(s)
    return s != o

if __name__ == "__main__":
    ch = [f for f in sorted(glob.glob("*.html")) if fix(f)]
    # mapa del sitio con fecha de hoy
    hoy = datetime.date.today().isoformat()
    sm = open("sitemap.xml", encoding="utf-8").read()
    sm = re.sub(r'<lastmod>[^<]*</lastmod>', f'<lastmod>{hoy}</lastmod>', sm)
    if 'aviso-legal' not in sm:
        sm = sm.replace('</urlset>', f'<url><loc>{SITE}aviso-legal</loc><lastmod>{hoy}</lastmod></url></urlset>')
    open("sitemap.xml", "w", encoding="utf-8").write(sm)
    print("cambiadas:", ", ".join(ch) or "ninguna")
