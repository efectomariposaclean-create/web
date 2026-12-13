#!/usr/bin/env python3
"""Página «Empresas» y páginas por sector, con el formulario de propuesta conectado a EM Operaciones.
Uso, desde la raíz de la web:  python3 herramientas/paginas_empresas.py
"""
import json, re, html, glob, datetime

SITE = "https://www.efectomariposaclean.es/"
BASE = open("flotas.html", encoding="utf-8").read()
HEAD_END = BASE.index("<main>") + len("<main>\n")
TAIL = BASE[BASE.index('<section class="band contact" id="contacto">'):]
FORM = BASE[BASE.index('<form class="panel" id="fleet"'):BASE.index('</form>') + len('</form>')]
BIZ = re.search(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@type": "LocalBusiness".*?)</script>', BASE, re.S).group(1)

def head(fn, title, desc):
    h = BASE[:HEAD_END]
    h = re.sub(r"<title>.*?</title>", f"<title>{html.escape(title)}</title>", h)
    for k in ('name="description"', 'property="og:description"'):
        h = re.sub(rf'(<meta {k} content=")[^"]*', lambda m: m.group(1) + html.escape(desc, quote=True), h)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + html.escape(title, quote=True), h)
    url = SITE + fn[:-5]
    h = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + url, h)
    h = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + url, h)
    h = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', h, flags=re.S)
    return h, url

def ld(objs): return "".join(f'<script type="application/ld+json">{json.dumps(o, ensure_ascii=False)}</script>\n' for o in objs)
def crumbs(items): return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}
def faqld(f): return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in f]}
def faqh(f): return "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in f)
def pagehead(crumb, kick, h1, lead, mid=""):
    return (f'<section class="band pagehead x-dark"><canvas class="x-bubbles" aria-hidden="true"></canvas><i class="x-gridbg" aria-hidden="true"></i>'
            f'<img class="wm" src="img/marca-agua.webp" alt="" aria-hidden="true"><div class="wrap" style="position:relative;z-index:2">\n'
            f' <div class="crumbs"><a href="index.html">Inicio</a> › {mid}{crumb}</div><p class="kick">{kick}</p><h1>{h1}</h1><p class="lead">{lead}</p></div></section>\n')

def form(info, sector, titulo):
    f = FORM.replace('<form class="panel" id="fleet" novalidate>', f'<form class="panel" id="fleet" data-info="{info}" data-sector="{html.escape(sector)}" novalidate>')
    f = re.sub(r'<h3>Pide una propuesta para tu flota</h3>', f'<h3>{titulo}</h3>', f)
    return f

# Lo que diferencia a Efecto Mariposa con empresas (igual en todas las páginas de sector)
PLATAFORMA = '''<section class="band x-app"><div class="wrap">
 <div style="text-align:center;max-width:760px;margin:0 auto 28px"><p class="kick">Para empresas</p><h2>Limpieza profesional con control total</h2><p>Detrás de cada limpieza hay una plataforma propia: cada vehículo, cada servicio y cada incidencia quedan registrados y a vuestro alcance.</p></div>
 <div class="grid">
  <article class="card"><div class="in"><h3>Registro por matrícula</h3><p>Cada vehículo con su historial de limpiezas, fotos e incidencias detectadas.</p></div></article>
  <article class="card"><div class="in"><h3>Albarán digital firmado</h3><p>Confirmáis cada servicio desde el móvil o en persona, sin papeles.</p></div></article>
  <article class="card"><div class="in"><h3>Área de empresa</h3><p>Acceso para vuestro equipo con permisos: responsable con facturas, coordinador sin ellas.</p></div></article>
  <article class="card"><div class="in"><h3>Equipo autónomo</h3><p>Llevamos generador y depósito de agua: limpiamos en vuestra base, nave o campa sin depender de vuestras tomas.</p></div></article>
 </div></div></section>
'''

S = [
 dict(fn="limpieza-alquiler-autocaravanas.html", nav="Alquiler de autocaravanas", info="Flota de empresa", sector="Alquiler de autocaravanas y campers",
  title="Limpieza para empresas de alquiler de autocaravanas y campers en Madrid",
  desc="Limpieza entre alquileres para empresas de alquiler de autocaravanas y campers en Madrid: rápida, por matrícula, con fotos, incidencias y albarán digital.",
  h1="Limpieza para empresas de alquiler de autocaravanas", lead="Cada vehículo listo para el siguiente cliente, a tiempo y con todo registrado.",
  h2="Del retorno a la entrega, sin cuellos de botella", p=["Entre un alquiler y el siguiente hay poco margen. Nos coordinamos con vuestras devoluciones y entregas para que cada autocaravana o camper salga impecable, por dentro y por fuera.",
   "Es lo que hacemos a diario con flotas de alquiler en la Comunidad de Madrid: limpieza interior completa, exterior, ozono cuando hace falta y registro de cada vehículo por matrícula."],
  items=["Limpieza completa entre alquileres: cocina, baño, salón, dormitorio y cabina", "Exterior y techo según rotación", "Ozono para olores de humedad, tabaco o mascotas", "Fotos e incidencias de cada vehículo: lo que el cliente devolvió, documentado", "Albarán digital por matrícula y día"],
  faqs=[("¿Os adaptáis a nuestras devoluciones y entregas?", "Sí. Organizamos el trabajo según vuestras rotaciones, también en temporada alta."), ("¿Registráis los desperfectos?", "Anotamos con fotos las incidencias que vemos al limpiar cada vehículo, para que las tengáis documentadas. Nosotros limpiamos: no reparamos."), ("¿Cómo se factura?", "Según la propuesta que acordemos: por servicio o agrupado, con el detalle de cada vehículo.")]),
 dict(fn="limpieza-concesionarios.html", nav="Concesionarios y compraventa", info="Coche de empresa", sector="Concesionarios y compraventa",
  title="Limpieza de vehículos para concesionarios y compraventas en Madrid",
  desc="Limpieza profesional de coches, furgonetas, autocaravanas y campers para concesionarios y compraventas en Madrid: preparación para exposición y entrega.",
  h1="Limpieza para concesionarios y compraventas", lead="Vehículos listos para exposición y entrega, también autocaravanas y campers de ocasión.",
  h2="Un vehículo limpio se vende antes", p=["El cliente decide en los primeros segundos. Dejamos cada vehículo limpio por dentro y por fuera, sin olores, para exposición, fotos de anuncio o entrega.",
   "Somos especialistas en autocaravanas y campers, así que también nos ocupamos de los de ocasión: cocina, baño y tapicerías, que es donde se nota."],
  items=["Coches, furgonetas, autocaravanas y campers", "Limpieza interior completa y tapicerías", "Ozono para eliminar olores en vehículos de ocasión", "Exterior para exposición o entrega", "Registro de cada vehículo con fotos"],
  faqs=[("¿Hacéis pulidos o reparación de pintura?", "No. Somos especialistas en limpieza profunda: no hacemos pulidos, chapa ni recuperación de carrocería."), ("¿Venís a nuestras instalaciones?", "Sí, a vuestra campa o nave en la Comunidad de Madrid, con nuestro propio equipo de agua y electricidad."), ("¿Podéis preparar varios vehículos a la vez?", "Sí. Cuéntanos el volumen y los plazos y preparamos una propuesta.")]),
 dict(fn="limpieza-rent-a-car-renting.html", nav="Rent a car y renting", info="Coche de empresa", sector="Rent a car y renting",
  title="Limpieza para rent a car y empresas de renting en Madrid",
  desc="Limpieza de coches y furgonetas entre alquileres y antes de la devolución del renting en Madrid. Por matrícula, con fotos y albarán digital.",
  h1="Limpieza para rent a car y renting", lead="Entre alquileres, antes de una devolución o para mantener la flota presentable.",
  h2="Rotación rápida, vehículos impecables", p=["En un rent a car cada hora cuenta. Limpiamos interior y exterior entre alquileres, coordinados con vuestras entregas.",
   "Y si tu empresa trabaja con renting, dejamos los vehículos listos antes de la devolución para evitar cargos por suciedad."],
  items=["Interior completo: asientos, salpicadero, alfombrillas y cristales", "Eliminación de pelos de mascota y olores", "Exterior a mano", "Preparación antes de la devolución de renting", "Registro por matrícula con fotos"],
  faqs=[("¿Trabajáis en nuestra base?", "Sí. Llevamos agua y generador propios, así que no dependemos de vuestras instalaciones."), ("¿Qué frecuencia podéis cubrir?", "La que necesite vuestra rotación: puntual, semanal o según entregas. Lo ajustamos en la propuesta.")]),
 dict(fn="limpieza-autobuses.html", nav="Autobuses y autocares", info="Autobús", sector="Autobuses, autocares y microbuses",
  title="Limpieza de autobuses, autocares y microbuses en Madrid",
  desc="Limpieza interior de autobuses, autocares y microbuses en Madrid: asientos, pasillo, cristales, puesto del conductor y ozono. Propuesta a medida.",
  h1="Limpieza de autobuses y autocares", lead="Asientos, pasillo, cristales y puesto del conductor: viajeros y conductores lo notan.",
  h2="La primera impresión de cada viaje", p=["Un autocar limpio y sin olores es parte del servicio. Limpiamos el interior a fondo, asiento por asiento, y el puesto del conductor.",
   "Trabajamos en vuestras cocheras o campa, en el horario que mejor encaje con vuestros servicios."],
  items=["Asientos y tapicerías", "Pasillo, suelos y portaequipajes", "Cristales interiores", "Puesto del conductor", "Ozono para olores"],
  faqs=[("¿Limpiáis por fuera?", "Nos centramos en el interior. Para el exterior, cuéntanos qué necesitáis y lo valoramos."), ("¿Trabajáis de noche o en fin de semana?", "Lo vemos en la propuesta según vuestros servicios y volumen.")]),
 dict(fn="limpieza-vtc-taxi.html", nav="VTC y taxi", info="Coche de empresa", sector="VTC y taxi",
  title="Limpieza de coches VTC y taxi en Madrid",
  desc="Limpieza interior y exterior de coches VTC y taxi en Madrid, para conductores y flotas: asientos, olores, cristales y exterior. A domicilio.",
  h1="Limpieza de coches VTC y taxi", lead="Tu coche es tu oficina: lo dejamos impecable para que lo note cada pasajero.",
  h2="Puntuación de cinco estrellas", p=["Un coche limpio y sin olores sube la valoración del pasajero. Limpiamos asientos, alfombrillas, salpicadero, cristales y exterior.",
   "Para conductores autónomos y para flotas, con la frecuencia que necesitéis."],
  items=["Asientos y tapicerías", "Olores (ozono)", "Salpicadero, mandos y cristales", "Exterior a mano", "Flotas: registro por matrícula"],
  faqs=[("¿Soy conductor autónomo, puedo pedirlo?", "Sí. Calcula el precio de tu coche en la web o pide propuesta si tienes varios."), ("¿Venís a donde está el coche?", "Sí, a domicilio en la Comunidad de Madrid.")]),
 dict(fn="limpieza-autoescuelas.html", nav="Autoescuelas", info="Coche de empresa", sector="Autoescuelas",
  title="Limpieza de coches y vehículos de autoescuela en Madrid",
  desc="Limpieza de coches, camiones y autobuses de prácticas de autoescuela en Madrid: interior, olores y exterior, en vuestras instalaciones.",
  h1="Limpieza para autoescuelas", lead="Coches de prácticas limpios para cada alumno, sin parar la actividad.",
  h2="Muchos alumnos, un mismo coche", p=["Por un coche de autoescuela pasan muchas personas al día. Limpieza e higiene de asientos, volante, mandos y cristales, y fuera olores.",
   "También camiones y autobuses de prácticas, en vuestras instalaciones."],
  items=["Volante, mandos y asientos", "Ozono para olores", "Cristales y salpicadero", "Exterior", "Camiones y autobuses de prácticas"],
  faqs=[("¿Podéis venir entre clases?", "Lo organizamos según vuestro horario para no parar la actividad."), ("¿Cuánto cuesta?", "Depende del número de vehículos y la frecuencia: te preparamos una propuesta.")]),
]
SECTORES = [("limpieza-alquiler-autocaravanas.html", "Alquiler de autocaravanas"), ("limpieza-concesionarios.html", "Concesionarios y compraventa"),
            ("limpieza-rent-a-car-renting.html", "Rent a car y renting"), ("flotas.html", "Flotas de furgonetas y coches"),
            ("cabezas-tractoras.html", "Cabezas tractoras y camiones"), ("limpieza-autobuses.html", "Autobuses y autocares"),
            ("limpieza-vtc-taxi.html", "VTC y taxi"), ("limpieza-autoescuelas.html", "Autoescuelas")]

for d in S:
    title = d["title"] + " | Efecto Mariposa Clean"
    h, url = head(d["fn"], title, d["desc"])
    srv = {"@context": "https://schema.org", "@type": "Service", "name": d["h1"], "serviceType": "Limpieza profesional de vehículos", "areaServed": "Comunidad de Madrid",
           "provider": {"@id": SITE + "#negocio", "@type": "LocalBusiness", "name": "Efecto Mariposa Clean", "url": SITE}, "audience": {"@type": "BusinessAudience", "name": d["sector"]}}
    h = h.replace("</head>", ld([json.loads(BIZ), srv, crumbs([("Inicio", SITE), ("Empresas", SITE + "empresas"), (d["nav"], url)]), faqld(d["faqs"])]) + "</head>", 1)
    otros = "".join(f'<li><a href="{f}">{n}</a></li>' for f, n in SECTORES if f != d["fn"])
    body = pagehead(d["nav"], "Empresas · " + d["sector"], d["h1"], d["lead"], '<a href="empresas.html">Empresas</a> › ')
    body += f'''<section class="band"><div class="wrap split">
 <div><p class="kick">{d["sector"]}</p><h2>{d["h2"]}</h2><div class="orn">✦</div>{"".join(f'<p class="lead">{p}</p>' for p in d["p"])}
  <div class="cta"><a class="btn b-gold" href="#propuesta">Pedir propuesta</a><a class="btn b-ghost" data-wa="Hola, escribo de una empresa ({html.escape(d['sector'])}) y nos interesa vuestro servicio de limpieza." href="#" target="_blank" rel="noopener">WhatsApp</a></div></div>
 <div><ul class="x-check" style="margin-top:0">{"".join(f'<li class="ok"><i></i>{i}</li>' for i in d["items"])}</ul></div></div></section>
{PLATAFORMA}<section class="band alt" id="propuesta"><div class="wrap split" style="align-items:start">
 <div><p class="kick">Propuesta</p><h2>Hablemos</h2><p class="lead">Cuéntanos qué necesitáis y te llamamos. Cada empresa tiene su volumen y su forma de trabajar, así que la propuesta es a medida.</p>
  <h3 style="margin-top:24px">Preguntas frecuentes</h3>{faqh(d["faqs"])}
  <h3 style="margin-top:24px">Otros sectores</h3><ul class="towns">{otros}</ul></div>
 <div>{form(d["info"], d["sector"], "Pide una propuesta")}</div></div></section>
'''
    open(d["fn"], "w", encoding="utf-8").write(h + body + TAIL)

# Página general de empresas
h, url = head("empresas.html", "Limpieza de vehículos para empresas en Madrid | Efecto Mariposa Clean",
              "Limpieza profesional de vehículos para empresas en Madrid: alquiler de autocaravanas, concesionarios, rent a car, flotas, camiones, autobuses, VTC y autoescuelas.")
h = h.replace("</head>", ld([json.loads(BIZ), crumbs([("Inicio", SITE), ("Empresas", url)])]) + "</head>", 1)
DESC = {"limpieza-alquiler-autocaravanas.html": "Entre alquileres, a tiempo y documentado.", "limpieza-concesionarios.html": "Listos para exposición y entrega.",
        "limpieza-rent-a-car-renting.html": "Rotación rápida y devoluciones sin cargos.", "flotas.html": "Reparto, comerciales y servicios.",
        "cabezas-tractoras.html": "Cabina y litera, la casa del conductor.", "limpieza-autobuses.html": "Asientos, pasillo y cristales.",
        "limpieza-vtc-taxi.html": "Cada pasajero lo nota.", "limpieza-autoescuelas.html": "Higiene para cada alumno."}
cards = "".join(f'<a class="card rv" href="{f}" style="text-decoration:none"><div class="in"><h3>{n}</h3><p>{DESC[f]}</p><p style="margin:0;color:var(--gold);font-weight:700">Ver más ›</p></div></a>' for f, n in SECTORES)
body = pagehead("Empresas", "Empresas", "Limpieza de vehículos para empresas", "Un solo proveedor de limpieza para toda vuestra flota, con registro de cada vehículo y una plataforma propia.")
body += f'''<section class="band"><div class="wrap"><p class="kick">Sectores</p><h2>Trabajamos con</h2><div class="orn">✦</div><div class="grid">{cards}</div></div></section>
{PLATAFORMA}<section class="band"><div class="wrap"><p class="kick">Cómo empezamos</p><h2>De la primera llamada a la primera limpieza</h2>
 <ol class="proc"><li><h3>Nos contáis</h3><p>Vehículos, volumen, ubicación y frecuencia.</p></li><li><h3>Visita y propuesta</h3><p>Conocemos vuestra operativa y os enviamos una propuesta a medida.</p></li><li><h3>Prueba</h3><p>Empezamos con unos vehículos para que comprobéis el resultado.</p></li><li><h3>En marcha</h3><p>Acceso a vuestra área de empresa y servicio regular.</p></li></ol></div></section>
<section class="band alt" id="propuesta"><div class="wrap split" style="align-items:start">
 <div><p class="kick">Propuesta</p><h2>Hablemos de vuestra empresa</h2><p class="lead">Somos especialistas en limpieza profunda de vehículos: no hacemos reparaciones, chapa ni pulidos. Lo que hacemos, lo hacemos a fondo y documentado.</p></div>
 <div>{form("Flota de empresa", "Empresa (general)", "Pide una propuesta")}</div></div></section>
'''
open("empresas.html", "w", encoding="utf-8").write(h + body + TAIL)

# Menú: «Flotas» pasa a «Empresas»; pie con los sectores; mapa del sitio y llms.txt
hoy = datetime.date.today().isoformat()
pie = '<div><h4>Empresas</h4>' + "".join(f'<a href="{f}">{n}</a>' for f, n in [("empresas.html", "Todas las soluciones")] + SECTORES) + '</div>'
for f in glob.glob("*.html"):
    s = open(f, encoding="utf-8").read(); o = s
    s = s.replace('<a href="flotas.html">Flotas</a>', '<a href="empresas.html">Empresas</a>')
    s = s.replace('<a href="flotas.html" aria-current=page>Flotas</a>', '<a href="empresas.html">Empresas</a>')
    s = re.sub(r'<div><h4>Empresas</h4>.*?</div>', '', s, flags=re.S)
    if "<footer>" in s:
        i = s.index("<footer>"); j = s.index("<div><h4>Contacto</h4>", i)
        s = s[:j] + pie + "\n  " + s[j:]
    if s != o: open(f, "w", encoding="utf-8").write(s)
sm = open("sitemap.xml", encoding="utf-8").read()
for f in ["empresas.html"] + [d["fn"] for d in S]:
    u = SITE + f[:-5]
    if f"<loc>{u}</loc>" not in sm: sm = sm.replace("</urlset>", f"<url><loc>{u}</loc><lastmod>{hoy}</lastmod></url></urlset>")
open("sitemap.xml", "w", encoding="utf-8").write(sm)
ll = open("llms.txt", encoding="utf-8").read()
if "## Empresas" not in ll:
    ll += "\n## Empresas (propuesta a medida)\n\n" + "".join(f"- [{n}]({SITE}{f[:-5]})\n" for f, n in [("empresas.html", "Limpieza de vehículos para empresas")] + SECTORES)
open("llms.txt", "w", encoding="utf-8").write(ll)
print("hecho:", len(S) + 1, "páginas")
