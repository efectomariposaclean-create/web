# -*- coding: utf-8 -*-
"""1) Páginas de zonas: pasan a hablar de todos los vehículos y llevan «Qué limpiamos en X».
2) Pie: columna Zonas corta con desplegable, autocaravanas y campers pasan a Servicios.
3) Cabeceras con foto en sectores, zonas, guías, coches, campers y ozono.
Idempotente. Ejecutar después de cabeceras.py."""
import re, pathlib, glob
R = pathlib.Path(__file__).resolve().parent.parent

TOWNS = {"valdemoro":"Valdemoro","pinto":"Pinto","ciempozuelos":"Ciempozuelos","getafe":"Getafe","parla":"Parla","aranjuez":"Aranjuez",
         "rivas-vaciamadrid":"Rivas-Vaciamadrid","alcala-de-henares":"Alcalá de Henares","madrid-capital":"Madrid capital"}
VEH = [("limpieza-autocaravanas-madrid.html","Autocaravanas","img/v-autocaravana.webp"),("limpieza-camper-madrid.html","Campers","img/v-camper.webp"),
       ("limpieza-autocaravanas-madrid.html","Caravanas","img/v-caravana.webp"),("limpieza-coches.html","Coches y SUV","img/veh/suv.webp"),
       ("flotas.html","Furgonetas","img/v-furgoneta.webp"),("cabezas-tractoras.html","Cabezas tractoras","img/veh/cabeza-tractora.webp"),
       ("cabezas-tractoras.html","Camiones","img/veh/camion.webp"),("limpieza-autobuses.html","Autobuses","img/veh/autobus.webp")]

# ---------- 1) Zonas ----------
for slug, name in TOWNS.items():
    f = R / f"limpieza-autocaravanas-{slug}.html"; h = f.read_text(encoding="utf-8")
    en = "en Madrid capital" if slug == "madrid-capital" else f"en {name}"
    h = re.sub(r"<title>[^<]*</title>", f"<title>Limpieza de autocaravanas, coches y vehículos de empresa {en} | Efecto Mariposa Clean</title>", h, 1)
    h = re.sub(r'(<meta name="description" content=")[^"]*', rf'\1Limpieza profesional de vehículos {en}: autocaravanas, campers, caravanas, coches, furgonetas, cabezas tractoras, camiones y autobuses. A domicilio o en nuestra base. Precio al momento.', h, 1)
    m = re.search(r'<p class="lead">[^<]*?(Estamos a [^<]*?)</p>', h)
    dist = m.group(1) if m else "Estamos en San Martín de la Vega."
    h = re.sub(r'(<div class="crumbs"><a href="index.html">Inicio</a> › )[^<]*', rf'\g<1>Limpieza {en}', h, 1)
    h = re.sub(r'<p class="kick">Autocaravanas · [^<]*</p>', f'<p class="kick">Zonas · {name}</p>', h, 1)
    h = re.sub(r"<h1>[^<]*</h1>", f"<h1>Limpieza de vehículos {en}</h1>", h, 1)
    h = re.sub(r'(<h1>[^<]*</h1>)<p class="lead">[^<]*</p>', rf'\1<p class="lead">Autocaravanas, campers, coches, furgonetas, camiones y autobuses: limpieza profesional {en}, a domicilio o en nuestra base. {dist}</p>', h, 1)
    h = h.replace("<h2>Tu hogar sobre ruedas, limpio sin moverte de", "<h2>Tu vehículo, limpio sin moverte de")
    h = h.replace('<p class="kick">Niveles</p><h2>Elige la limpieza</h2>', '<p class="kick">Autocaravanas, campers y caravanas</p><h2>Elige la limpieza</h2>')
    if 'class="band x-secband x-zveh"' not in h:
        cards = "".join(f'<a class="x-sec rv" href="{u}"><span class="x-sec-v"><img src="{i}" alt="" loading="lazy"></span><b>{t}</b><span class="x-sec-m">Ver más ›</span></a>' for u,t,i in VEH)
        sec = (f'<section class="band x-secband x-zveh"><div class="wrap"><p class="kick">{name}</p><h2>Qué limpiamos {en}</h2><div class="orn">✦</div>'
               f'<div class="x-secs">{cards}</div><p class="note" style="margin-top:14px">¿Tienes una empresa con varios vehículos? <a href="empresas.html">Mira las soluciones para empresas</a>.</p></div></section>')
        # después de la primera sección de contenido (la que sigue a la cabecera)
        i = h.index("</section>", h.index("<h2>Tu vehículo, limpio sin moverte de")) + len("</section>")
        h = h[:i] + "\n" + sec + h[i:]
    f.write_text(h, encoding="utf-8")
print("zonas ok")

# ---------- 2) Pie ----------
SERV = ('<div><h4>Servicios</h4><a href="servicios.html">Niveles de limpieza</a><a href="limpieza-autocaravanas-madrid.html">Autocaravanas y caravanas</a>'
        '<a href="limpieza-camper-madrid.html">Campers</a><a href="limpieza-coches.html">Coches y SUV</a><a href="tratamiento-ozono.html">Tratamiento de ozono</a>'
        '<a href="bonos.html">Bonos de mantenimiento</a><a href="tarjeta-regalo.html">Tarjeta regalo</a><a href="guias.html">Guías y consejos</a><a href="colaboradores.html">Gana dinero extra</a></div>')
vis = ["madrid-capital","valdemoro","pinto","getafe"]
ZON = ('<div><h4>Zonas</h4>' + "".join(f'<a href="limpieza-autocaravanas-{s}.html">{TOWNS[s]}</a>' for s in vis)
       + '<details class="fzon"><summary>Más localidades</summary>' + "".join(f'<a href="limpieza-autocaravanas-{s}.html">{n}</a>' for s,n in TOWNS.items() if s not in vis)
       + '</details><span class="fzon-n">Y toda la Comunidad de Madrid</span></div>')
for fn in glob.glob(str(R / "*.html")):
    f = pathlib.Path(fn); h = f.read_text(encoding="utf-8")
    if "<footer" not in h: continue
    h2 = re.sub(r'<div><h4>Servicios</h4>.*?</div>', SERV, h, 1, flags=re.S)
    h2 = re.sub(r'<div><h4>Zonas</h4>.*?(</details><span class="fzon-n">[^<]*</span>)?</div>', ZON, h2, 1, flags=re.S)
    if h2 != h: f.write_text(h2, encoding="utf-8")
print("pie ok")

# ---------- 3) Cabeceras ----------
def chip(*items, t="Efecto Mariposa"):
    return '<div class="x-fh-live x-fh-chip" aria-hidden="true"><b>%s</b>%s</div>' % (t, "".join(f"<span>{i}</span>" for i in items))
EMP = lambda: [("b-gold","#propuesta","Pedir propuesta"),("b-ghost","#contacto","Hablar con nosotros")]
PART = lambda: [("b-gold","presupuesto.html","Calcular precio"),("b-ghost","#contacto","Hablar con nosotros")]
GUIA = lambda: [("b-gold","presupuesto.html","Calcular precio"),("b-ghost","guias.html","Más guías")]
P = {
 "limpieza-alquiler-autocaravanas.html": ("cab-alquiler","Flota de autocaravanas de alquiler revisada entre alquileres",EMP(),chip("Entre alquileres","Con fotos","Albarán digital",t="Alquiler")),
 "limpieza-concesionarios.html": ("cab-concesionarios","Coches recién limpiados en la exposición de un concesionario",EMP(),chip("Exposición","Entregas","Compraventa",t="Concesionarios")),
 "limpieza-rent-a-car-renting.html": ("cab-rentacar","Fila de coches de alquiler listos para el siguiente cliente",EMP(),chip("Rotación rápida","Devoluciones",t="Rent a car")),
 "limpieza-autobuses.html": ("cab-autobuses-v2","Limpieza de los asientos de un autocar",EMP(),chip("Asientos","Pasillo","Cristales",t="Autobuses")),
 "limpieza-vtc-taxi.html": ("cab-vtc","Un VTC y un taxi limpios de noche en Madrid",EMP(),chip("Interior","Tapicería","Olores",t="VTC y taxi")),
 "limpieza-autoescuelas.html": ("cab-autoescuelas","Coches de autoescuela limpios en la pista de prácticas",EMP(),chip("Volante","Asientos","Higiene",t="Autoescuelas")),
 "flotas.html": ("cab-flotas","Flota de furgonetas de reparto limpia en su base",EMP(),chip("Furgonetas","Coches de empresa","En vuestra base",t="Flotas")),
 "cabezas-tractoras.html": ("cab-tractoras","Cabezas tractoras limpias con la cabina abierta",[("b-gold","#fleet","Pedir propuesta"),("b-ghost","#contacto","Hablar con nosotros")],chip("Cabina","Litera","Camiones",t="Transporte")),
 "limpieza-coches.html": ("cab-coches-v2","Limpieza interior de un SUV a domicilio",PART(),chip("Interior","Exterior","Tapicería",t="Coches y SUV")),
 "limpieza-camper-madrid.html": ("cab-camper","Camper limpia junto a un lago al atardecer",PART(),chip("Interior","Exterior","Ozono",t="Campers")),
 "tratamiento-ozono.html": ("cab-ozono","Tratamiento de ozono dentro de una autocaravana",PART(),chip("Olores","Humedad","Desinfección",t="Ozono")),
 "guias.html": ("cab-guias","Puerta de una autocaravana con una libreta de notas",GUIA()[:1],chip("Invierno","Olores","Frecuencia",t="Guías")),
 "guia-preparar-autocaravana-invierno.html": ("cab-invierno","Autocaravana en un paisaje nevado",GUIA(),chip("Guía práctica",t="Invierno")),
 "guia-quitar-olor-humedad-autocaravana.html": ("cab-humedad","Dormitorio de autocaravana ventilado y luminoso",GUIA(),chip("Guía práctica",t="Olores y humedad")),
 "guia-cada-cuanto-limpiar-autocaravana.html": ("cab-cadacuanto","Calendario sobre la mesa de una autocaravana",GUIA(),chip("Guía práctica",t="Frecuencia")),
 "limpieza-autocaravanas-madrid.html": ("portada","Autocaravana y camper limpias al atardecer",PART(),chip("Autocaravanas","Campers","Caravanas",t="Madrid")),
}
for s, n in TOWNS.items():
    P[f"limpieza-autocaravanas-{s}.html"] = ("portada", "Camper y autocaravana limpias al atardecer", PART(), chip("Autocaravanas","Coches","Furgonetas","Camiones",t=n))

for fn, (img, alt, btns, ch) in P.items():
    f = R / fn; h = f.read_text(encoding="utf-8")
    m = re.search(r'<main>\s*(<section class="(band pagehead x-dark|x-fhero x-fhp)".*?</section>)', h, re.S)
    assert m, fn
    old = m.group(1)
    g = lambda pat: (re.search(pat, old, re.S).group(0) if re.search(pat, old, re.S) else "")
    crumbs, kick, h1, lead = g(r'<div class="crumbs">.*?</div>'), g(r'<p class="kick">.*?</p>'), g(r'<h1>.*?</h1>'), g(r'<p class="lead">.*?</p>')
    if 'id="propuesta"' not in h: btns = [b if b[1] != "#propuesta" else (b[0], "#fleet" if 'id="fleet"' in h else "#contacto", b[2]) for b in btns]
    srcm = f"img/{img}.webp" if img == "portada" else f"img/{img}-m.webp"
    media = (f'<picture><source media="(max-width:700px)" srcset="{srcm}"><img class="x-fh-img" src="img/{img}.webp" width="1493" height="640" alt="{alt}" fetchpriority="high"></picture>')
    bt = "".join(f'<a class="btn {k}" href="{u}">{t}</a>' for k,u,t in btns)
    new = (f'<section class="x-fhero x-fhp" aria-label="{re.sub("<[^>]+>","",h1)}">\n <div class="x-fh-stage">\n  {media}\n'
           f'  <i class="x-fh-shade" aria-hidden="true"></i><i class="x-fh-scan" aria-hidden="true"></i>\n  {ch}\n </div>\n'
           f' <div class="x-fh-copy"><div class="wrap">\n  {crumbs}\n  {kick}\n  {h1}\n  {lead}\n  <div class="x-fh-btns">{bt}</div>\n </div></div>\n</section>')
    h = h.replace(old, new, 1); f.write_text(h, encoding="utf-8")
print("cabeceras ok", len(P))
