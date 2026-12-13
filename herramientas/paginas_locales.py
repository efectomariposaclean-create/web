#!/usr/bin/env python3
"""Crea las páginas por pueblo y las guías a partir de la plantilla de una página local ya publicada.
Uso, desde la raíz de la web:  python3 herramientas/paginas_locales.py
"""
import json, re, html

SITE = "https://www.efectomariposaclean.es/"
BASE = open("limpieza-autocaravanas-madrid.html", encoding="utf-8").read()
HEAD_END = BASE.index("<main>") + len("<main>\n")
NIVELES = BASE[BASE.index('<section class="band alt"><div class="wrap"><p class="kick">Niveles'):BASE.index('<section class="band alt"><div class="wrap split" style="align-items:start">')]
TAIL = BASE[BASE.index('<section class="band contact" id="contacto">'):]
BIZ = re.search(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@type": "LocalBusiness".*?)</script>', BASE, re.S).group(1)

def head(fn, title, desc):
    h = BASE[:HEAD_END]
    h = re.sub(r"<title>.*?</title>", f"<title>{html.escape(title)}</title>", h)
    h = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + html.escape(desc, quote=True), h)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + html.escape(title, quote=True), h)
    h = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + html.escape(desc, quote=True), h)
    url = SITE + fn[:-5]
    h = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + url, h)
    h = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + url, h)
    h = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', h, flags=re.S)
    return h, url

def ld(objs):
    return "".join(f'<script type="application/ld+json">{json.dumps(o, ensure_ascii=False)}</script>\n' for o in objs)

def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}

def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in faqs]}

def pagehead(crumb, kick, h1, lead, mid=""):
    return (f'<section class="band pagehead x-dark"><canvas class="x-bubbles" aria-hidden="true"></canvas><i class="x-gridbg" aria-hidden="true"></i>'
            f'<img class="wm" src="img/marca-agua.webp" alt="" aria-hidden="true"><div class="wrap" style="position:relative;z-index:2">\n'
            f' <div class="crumbs"><a href="index.html">Inicio</a> › {mid}{crumb}</div><p class="kick">{kick}</p><h1>{h1}</h1><p class="lead">{lead}</p></div></section>\n')

def faq_html(faqs):
    return "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs)

WA = '<a class="btn b-ghost" data-wa="Hola, quería presupuesto para limpiar mi vehículo." href="#" target="_blank" rel="noopener">WhatsApp</a>'

# ------------------------------------------------------------------ pueblos
T = {
 "valdemoro": dict(n="Valdemoro", t="unos 15 minutos", rec=True, extra="Valdemoro está en nuestra zona de recogida: si te viene mejor, pasamos a por tu autocaravana sin coste, la limpiamos en nuestra base y luego vienes tú a por ella."),
 "pinto": dict(n="Pinto", t="unos 15 minutos", rec=True, extra="Pinto está en nuestra zona de recogida: podemos pasar a por tu vehículo sin coste, limpiarlo en nuestra base y avisarte para que vengas a por él."),
 "ciempozuelos": dict(n="Ciempozuelos", t="unos 10-15 minutos", rec=True, extra="Ciempozuelos está pegado a nuestra base, dentro de la zona de recogida gratuita: lo recogemos, lo limpiamos en la base y vienes tú a por él."),
 "getafe": dict(n="Getafe", t="unos 25 minutos", rec=False, extra="En Getafe solemos trabajar a domicilio, en tu parcela, garaje o nave, o puedes traer el vehículo a nuestra base de San Martín de la Vega sin suplemento."),
 "parla": dict(n="Parla", t="unos 20 minutos", rec=False, extra="En Parla vamos a domicilio, o puedes traer la autocaravana a nuestra base de San Martín de la Vega, a un paso, sin suplemento."),
 "aranjuez": dict(n="Aranjuez", t="unos 25 minutos", rec=False, extra="En Aranjuez y alrededores trabajamos a domicilio, o puedes acercar el vehículo a nuestra base de San Martín de la Vega, sin suplemento."),
 "rivas-vaciamadrid": dict(n="Rivas-Vaciamadrid", t="unos 20 minutos", rec=False, extra="En Rivas trabajamos a domicilio, o puedes traer el vehículo a nuestra base de San Martín de la Vega, sin suplemento."),
 "alcala-de-henares": dict(n="Alcalá de Henares", t="unos 40 minutos", rec=False, extra="En Alcalá de Henares, además de ir a domicilio, trabajamos con cita en un recinto de la ciudad: allí no hay suplemento."),
 "madrid-capital": dict(n="Madrid capital", t="unos 30 minutos", rec=False, extra="En Madrid capital vamos donde esté guardado tu vehículo: parking, garaje, nave o parcela, siempre que se pueda trabajar alrededor de él. Si te encaja, también puedes traerlo a nuestra base de San Martín de la Vega, sin suplemento."),
}
PAGES = []
for slug, d in T.items():
    n = d["n"]; fn = f"limpieza-autocaravanas-{slug}.html"
    title = f"Limpieza de autocaravanas y campers en {n} | Efecto Mariposa Clean"
    desc = f"Limpieza profesional de autocaravanas, campers y caravanas en {n}: interior, exterior, tapicerías y ozono. A domicilio o en nuestra base, a {d['t']}. Precio al momento."
    faqs = [
     (f"¿Venís a {n} a limpiar la autocaravana?", f"Sí. Vamos a domicilio en {n} con un suplemento del 10 %, o puedes traerla a nuestra base de San Martín de la Vega, a {d['t']}, sin suplemento." + (" También podemos recogerla gratis y la recoges tú en la base cuando esté lista." if d["rec"] else "")),
     ("¿Necesitáis agua o enchufe?", "No es imprescindible: llevamos generador y depósito de agua propios. Solo necesitamos espacio para trabajar alrededor del vehículo."),
     ("¿Cuánto cuesta?", "El interior estándar va de 199 € (mini camper) a 309 € (autocaravana integral), IVA incluido. En la calculadora de la web ves el precio exacto de tu vehículo en un minuto."),
     ("¿Cuánto tarda la limpieza?", "Depende del tamaño y del nivel: una limpieza estándar suele llevar unas horas. Te lo confirmamos al darte la cita."),
     ("¿Hacéis reparaciones o pulidos?", "No. Somos especialistas en limpieza profunda: no hacemos reparaciones, chapa ni pulidos de carrocería."),
    ]
    h, url = head(fn, title, desc)
    h = h.replace("</head>", ld([json.loads(BIZ), crumbs_ld([("Inicio", SITE), (f"Autocaravanas en {n}", url)]), faq_ld(faqs)]) + "</head>", 1)
    body = pagehead(f"Autocaravanas en {n}", f"Autocaravanas · {n}", f"Limpieza de autocaravanas y campers en {n}",
                    f"Interior, exterior, tapicerías y ozono para tu autocaravana, camper o caravana en {n}. Estamos a {d['t']}, en San Martín de la Vega.")
    body += f'''<section class="band"><div class="wrap split">
 <div><p class="kick">{n}</p><h2>Tu hogar sobre ruedas, limpio sin moverte de {n}</h2><div class="orn">✦</div>
  <p class="lead">{d["extra"]}</p>
  <p class="lead">Llevamos generador y depósito de agua propios, así que no necesitas enchufe ni toma de agua. Solo un sitio donde podamos trabajar alrededor del vehículo.</p>
  <div class="cta"><a class="btn b-gold" href="presupuesto.html">Calcular mi precio</a>{WA}</div></div>
 <div><ul class="x-check" style="margin-top:0">
  <li class="ok"><i></i>A {d["t"]} de nuestra base</li>
  <li class="ok"><i></i>A domicilio (+10 %) o en nuestra base, sin suplemento</li>
  {"<li class=\"ok\"><i></i>Recogida gratis en " + n + "</li>" if d["rec"] else "<li class=\"ok\"><i></i>Cita a tu medida, de lunes a sábado</li>"}
  <li class="ok"><i></i>Precio cerrado con IVA antes de empezar</li>
  <li class="ok"><i></i>Fotos del antes y el después en tu área de cliente</li></ul></div></div></section>
'''
    body += NIVELES
    otros = "".join(f'<li><a href="limpieza-autocaravanas-{s}.html">{v["n"]}</a></li>' for s, v in T.items() if s != slug)
    body += f'''<section class="band alt"><div class="wrap split" style="align-items:start">
 <div><p class="kick">Preguntas</p><h2>Dudas frecuentes en {n}</h2>{faq_html(faqs)}</div>
 <div><p class="kick">Cerca de {n}</p><h2>También estamos en</h2><ul class="towns">{otros}<li><a href="limpieza-autocaravanas-madrid.html">Toda la Comunidad de Madrid</a></li></ul></div></div></section>
'''
    open(fn, "w", encoding="utf-8").write(h + body + TAIL)
    PAGES.append((fn, n))

# ------------------------------------------------------------------ guías
G = [
 ("guia-preparar-autocaravana-invierno.html", "Cómo preparar la autocaravana para el invierno",
  "Guía práctica para dejar tu autocaravana o camper lista para el invierno: vaciar aguas, cuidar la humedad, la batería y el interior, y qué limpiar antes de guardarla.",
  "Antes de guardarla unos meses, unos pocos pasos evitan humedades, malos olores y sorpresas en primavera.",
  [("Vacía todas las aguas", "Vacía el depósito de limpias, el de grises y el WC químico, y deja los grifos abiertos un momento para que no quede agua en las tuberías. Con heladas, el agua que se queda dentro puede romper grifos, bomba o calentador."),
   ("Limpia a fondo antes de cerrar", "Los restos de comida, las migas y la grasa de la cocina son lo que más olores y bichos provoca durante el parón. Limpia nevera, armarios, baño y suelos, y deja la nevera entreabierta."),
   ("Controla la humedad", "Ventila un buen rato antes de cerrarla, aparta colchones y cojines de las paredes y deja armarios entreabiertos. Un absorbente de humedad en el salón y otro en el baño ayuda mucho."),
   ("Cuida la batería", "Desconecta la batería de servicio o déjala cargando con un cargador de mantenimiento o con la placa solar, según tu instalación. Una batería descargada en invierno se estropea."),
   ("Exterior y juntas", "Un lavado antes del invierno quita la suciedad que, con la lluvia, acaba en chorretones. Revisa juntas y claraboyas: es por donde entra el agua."),
   ("Al volver en primavera", "Ventila, revisa que no haya humedad ni olores y haz una limpieza antes del primer viaje. Si nota olor a cerrado, el tratamiento de ozono lo elimina.")],
  [("¿Hacéis la limpieza antes de guardarla?", "Sí. Es uno de los momentos que más nos piden: una limpieza al guardarla y otra antes de la temporada. Es justo lo que incluye el bono Escapadas (2 limpiezas al año)."),
   ("¿El ozono quita el olor a cerrado?", "Sí, el tratamiento de ozono elimina olores de humedad, tabaco o mascotas. Va incluido en la limpieza intensiva y se puede añadir como extra a las demás.")]),
 ("guia-quitar-olor-humedad-autocaravana.html", "Cómo quitar el olor a humedad de la autocaravana o la camper",
  "Por qué huele a humedad la autocaravana o la camper y cómo quitar el olor de verdad: ventilación, limpieza de tapicerías, armarios y tratamiento de ozono.",
  "El olor a humedad no se va con ambientador: hay que quitar lo que lo provoca.",
  [("Encuentra el origen", "Suele estar en colchones, cojines y tapicerías, en armarios cerrados, bajo los asientos, en el baño o en alguna junta por donde entra agua. Si hay manchas oscuras o zonas húmedas, empieza por ahí."),
   ("Ventila y seca", "Abre todo, saca colchones y cojines al sol si puedes y deja corriente de aire. Sin secar primero, cualquier limpieza dura poco."),
   ("Limpia tejidos y superficies", "Aspira a fondo y limpia tapicerías, colchones y cortinas: guardan la humedad y el olor. Limpia también armarios por dentro, nevera y baño."),
   ("Trata el ambiente", "El tratamiento de ozono llega a donde no llega el trapo: tejidos, conductos y huecos. Elimina el olor en lugar de taparlo."),
   ("Evita que vuelva", "Ventila tras cada viaje, no guardes ropa ni toallas húmedas y usa absorbentes de humedad cuando esté parada. Si el olor vuelve siempre al mismo sitio, revisa juntas y claraboyas.")],
  [("¿Cuánto cuesta el tratamiento de ozono?", "Va incluido en la limpieza intensiva y, en las demás, se añade como extra. En la calculadora ves el precio exacto para tu vehículo."),
   ("¿Limpiáis tapicerías y colchones?", "Sí: las tapicerías a fondo van incluidas en la intensiva, y los colchones se pueden añadir como extra.")]),
 ("guia-cada-cuanto-limpiar-autocaravana.html", "¿Cada cuánto hay que limpiar una autocaravana?",
  "Cada cuánto conviene hacer una limpieza profesional a la autocaravana, camper o caravana según el uso, y qué limpieza elegir en cada momento del año.",
  "Depende de cuánto la uses, pero hay dos momentos que no deberían faltar.",
  [("Uso ocasional (escapadas sueltas)", "Dos limpiezas al año bastan: una antes de la temporada y otra al guardarla. Es lo que cubre el bono Escapadas."),
   ("Uso frecuente (fines de semana y vacaciones)", "Cuatro al año: antes y después del verano, y una en primavera y otra en otoño. Es el bono Temporadas, el más elegido."),
   ("Uso intensivo o viajes largos", "Seis al año, o una cada dos meses, sobre todo si viajáis con niños o mascotas. Es el bono Siempre a punto."),
   ("¿Estándar o intensiva?", "La estándar es una limpieza completa para mantenerla. La intensiva, con tapicerías, ozono y desmontaje de asientos cuando se puede, es para cuando hace tiempo que no se limpia a fondo o huele a cerrado."),
   ("Entre limpieza y limpieza", "Ventila tras cada viaje, vacía aguas grises, limpia la nevera y aspira lo básico. Así la limpieza profesional rinde mucho más.")],
  [("¿Qué ahorro tienen los bonos?", "Escapadas (2 limpiezas) un 7 %, Temporadas (4) un 10 % y Siempre a punto (6) un 12 %, frente a pagarlas sueltas."),
   ("¿Puedo empezar con una limpieza suelta?", "Sí. Calcula el precio en la web y, si creas tu cuenta, tienes un 10 % en tu primer servicio desde 150 €.")]),
]
GUIAS = []
for fn, h1, desc, lead, steps, faqs in G:
    title = f"{h1} | Efecto Mariposa Clean"
    h, url = head(fn, title, desc)
    art = {"@context": "https://schema.org", "@type": "Article", "headline": h1, "description": desc, "inLanguage": "es",
           "author": {"@type": "Organization", "name": "Efecto Mariposa Clean", "url": SITE},
           "publisher": {"@type": "Organization", "name": "Efecto Mariposa Clean", "logo": {"@type": "ImageObject", "url": SITE + "img/logo.webp"}},
           "datePublished": "2026-12-13", "dateModified": "2026-12-13", "mainEntityOfPage": url, "image": SITE + "img/compartir.jpg"}
    h = h.replace("</head>", ld([art, crumbs_ld([("Inicio", SITE), ("Guías", SITE + "guias"), (h1, url)]), faq_ld(faqs)]) + "</head>", 1)
    body = pagehead(h1, "Guía práctica", h1, lead, '<a href="guias.html">Guías</a> › ')
    pasos = "".join(f"<h3>{i}. {t}</h3><p>{p}</p>" for i, (t, p) in enumerate(steps, 1))
    body += f'''<section class="band"><div class="wrap" style="max-width:820px">
 {pasos}
 <div class="promo-band" style="margin:34px 0 0;border-radius:22px"><div class="wrap promo-in" style="padding:22px"><div><p class="kick" style="color:var(--goldL);margin:0">¿Lo hacemos nosotros?</p><p style="margin:6px 0 0;color:#fff">Limpiamos tu autocaravana, camper o caravana a domicilio o en nuestra base. Precio al momento, con IVA.</p></div><a class="btn b-gold" href="presupuesto.html">Calcular mi precio</a></div></div>
 <h2 style="margin-top:40px">Preguntas frecuentes</h2>{faq_html(faqs)}
 <p style="margin-top:28px">Más guías: {" · ".join(f'<a href="{f2}">{t2}</a>' for f2, t2, *_ in G if f2 != fn)}</p>
</div></section>
'''
    open(fn, "w", encoding="utf-8").write(h + body + TAIL)
    GUIAS.append((fn, h1, desc))

# índice de guías
h, url = head("guias.html", "Guías para cuidar tu autocaravana | Efecto Mariposa Clean", "Guías prácticas para cuidar y limpiar tu autocaravana, camper o caravana: invierno, olores y humedad, y cada cuánto limpiarla.")
h = h.replace("</head>", ld([crumbs_ld([("Inicio", SITE), ("Guías", url)])]) + "</head>", 1)
cards = "".join(f'<a class="card rv" href="{f}" style="text-decoration:none;padding:22px"><h3 style="margin-top:0">{t}</h3><p style="margin:0;color:var(--soft)">{d}</p></a>' for f, t, d in GUIAS)
body = pagehead("Guías", "Consejos", "Guías para cuidar tu autocaravana", "Lo que más nos preguntáis, explicado paso a paso.")
body += f'<section class="band"><div class="wrap"><div class="grid">{cards}</div></div></section>\n'
open("guias.html", "w", encoding="utf-8").write(h + body + TAIL)

# ------------------------------------------------------------------ enlaces en el pie, mapa del sitio y llms.txt
import glob, datetime
hoy = datetime.date.today().isoformat()
zonas = "".join(f'<a href="{f}">Autocaravanas en {n}</a>' for f, n in PAGES)
for f in glob.glob("*.html"):
    full = open(f, encoding="utf-8").read(); o = full
    if "<footer>" not in full: continue
    i = full.index("<footer>"); s = full[i:]
    s = re.sub(r'<a href="limpieza-autocaravanas-(?!madrid\.html)[a-z-]+\.html">Autocaravanas en [^<]+</a>', '', s)
    s = s.replace('<a href="limpieza-camper-madrid.html">Campers en Madrid</a>', '<a href="limpieza-camper-madrid.html">Campers en Madrid</a>' + zonas, 1)
    if 'href="guias.html">Guías' not in s:
        s = s.replace('<a href="tratamiento-ozono.html">Tratamiento de ozono</a>', '<a href="tratamiento-ozono.html">Tratamiento de ozono</a><a href="guias.html">Guías y consejos</a>', 1)
    s = full[:i] + s
    if s != o: open(f, "w", encoding="utf-8").write(s)
sm = open("sitemap.xml", encoding="utf-8").read()
for f in [p[0] for p in PAGES] + [g[0] for g in GUIAS] + ["guias.html"]:
    u = SITE + f[:-5]
    if f"<loc>{u}</loc>" not in sm:
        sm = sm.replace("</urlset>", f"<url><loc>{u}</loc><lastmod>{hoy}</lastmod></url></urlset>")
open("sitemap.xml", "w", encoding="utf-8").write(sm)
ll = open("llms.txt", encoding="utf-8").read()
if "## Guías" not in ll:
    ll += "\n## Guías\n\n" + "".join(f"- [{t}]({SITE}{f[:-5]})\n" for f, t, d in GUIAS)
    ll += "\n## Páginas por localidad\n\n" + "".join(f"- [Limpieza de autocaravanas en {n}]({SITE}{f[:-5]})\n" for f, n in PAGES)
open("llms.txt", "w", encoding="utf-8").write(ll)
print("pueblos:", len(PAGES), "guías:", len(GUIAS))
