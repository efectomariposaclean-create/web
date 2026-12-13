# -*- coding: utf-8 -*-
"""Cabeceras con foto (o vídeo) en servicios, bonos, tarjeta regalo, colaboradores,
nosotros y presupuesto. Idempotente: sustituye la primera sección de <main>."""
import re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent

def chip(html): return f'<div class="x-fh-live x-fh-chip" aria-hidden="true">{html}</div>'
STAMPS = '<b>Tu bono</b><span class="x-stamps"><i class="s"></i><i class="s"></i><i class="s"></i><i></i><i></i><i></i></span><span>3 de 6 visitas</span>'

P = {
 "servicios.html": dict(img="servicios-cabecera", alt="Limpieza profesional del salón de una autocaravana", video="img/servicios.mp4",
   btns=[("b-gold","presupuesto.html","Calcular precio"),("b-ghost","#explora","Ver cada zona")],
   chip=chip('<b>Servicios</b><span>Interior</span><span>Exterior</span><span>Ozono</span><span>Tapicerías</span>')),
 "bonos.html": dict(img="bonos-cabecera", alt="Entrega de un bono de mantenimiento a una pareja junto a su autocaravana",
   btns=[("b-gold","#bonoWidget","Ver precios de bonos"),("b-ghost","presupuesto.html#bono","Calcular el mío")], chip=chip(STAMPS)),
 "tarjeta-regalo.html": dict(img="regalo-cabecera", alt="Tarjeta regalo de Efecto Mariposa en su caja, con una vela de cumpleaños",
   btns=[("b-gold","#gift","Crear mi tarjeta")],
   chip=chip('<b>Para</b><span>Cumpleaños</span><span>Aniversario</span><span>Jubilación</span><span>Navidad</span>')),
 "colaboradores.html": dict(img="colaboradores-cabecera", alt="Amigos compartiendo una recomendación desde el móvil junto a varios vehículos",
   btns=[("b-gold","https://efectomariposaclean-create.github.io/em-operaciones/cliente.html#colabora","Quiero ser colaborador"),("b-ghost","#como","Cómo funciona")],
   chip=chip('<b>Tu enlace</b><span>Recomiendas</span><span>Contratan</span><span><em>+</em> ganas</span>')),
 "sobre-nosotros.html": dict(img="equipo-cabecera", alt="Equipo de Efecto Mariposa con uniforme junto a sus furgonetas",
   btns=[("b-gold","presupuesto.html","Calcular precio"),("b-ghost","#contacto","Hablar con nosotros")],
   chip=chip('<b>Efecto Mariposa</b><span>Limpieza profesional</span><span>A domicilio</span>')),
 "presupuesto.html": dict(img="presupuesto-cabecera", alt="Todos los vehículos que limpiamos: turismos, campers, caravanas, autocaravanas, furgonetas, camiones y autobuses",
   btns=[("b-gold","#calc","Empezar")],
   chip=chip('<b>Al momento</b><span>Precio con IVA</span><span>Sin crear cuenta</span>')),
}

for fn, c in P.items():
    f = R / fn; h = f.read_text(encoding="utf-8")
    m = re.search(r'<main>\s*(<section class="(band pagehead x-dark|x-fhero x-fhp)".*?</section>)', h, re.S)
    assert m, fn
    old = m.group(1)
    crumbs = re.search(r'<div class="crumbs">.*?</div>', old, re.S).group(0)
    kick = re.search(r'<p class="kick">.*?</p>', old, re.S).group(0)
    h1 = re.search(r'<h1>.*?</h1>', old, re.S).group(0)
    lead = re.search(r'<p class="lead">.*?</p>', old, re.S).group(0)
    i = c["img"]
    if c.get("video"):
        media = (f'<video class="x-hvid x-fh-img" muted loop playsinline preload="none" data-auto poster="img/{i}.webp" aria-hidden="true">'
                 f'<source src="{c["video"]}" type="video/mp4"></video>')
    else:
        media = (f'<picture><source media="(max-width:700px)" srcset="img/{i}-m.webp">'
                 f'<img class="x-fh-img" src="img/{i}.webp" width="1493" height="640" alt="{c["alt"]}" fetchpriority="high"></picture>')
    btns = "".join(f'<a class="btn {k}" href="{u}"{" data-area" if "cliente.html" in u else ""}>{t}</a>' for k,u,t in c["btns"])
    new = (f'<section class="x-fhero x-fhp" aria-label="{re.sub("<[^>]+>","",h1)}">\n <div class="x-fh-stage">\n  {media}\n'
           f'  <i class="x-fh-shade" aria-hidden="true"></i><i class="x-fh-scan" aria-hidden="true"></i>\n  {c["chip"]}\n </div>\n'
           f' <div class="x-fh-copy"><div class="wrap">\n  {crumbs}\n  {kick}\n  {h1}\n  {lead}\n  <div class="x-fh-btns">{btns}</div>\n </div></div>\n</section>')
    h = h.replace(old, new, 1)
    f.write_text(h, encoding="utf-8"); print("ok", fn)

# Menú: «Empresas» en dorado en empresas y sus sectores
for fn in ["empresas.html","flotas.html","cabezas-tractoras.html","limpieza-alquiler-autocaravanas.html","limpieza-concesionarios.html",
           "limpieza-rent-a-car-renting.html","limpieza-autobuses.html","limpieza-vtc-taxi.html","limpieza-autoescuelas.html"]:
    f = R / fn; h = f.read_text(encoding="utf-8")
    h2 = h.replace('<a href="empresas.html">Empresas</a>', '<a href="empresas.html" aria-current=page>Empresas</a>', 1)
    if h2 != h: f.write_text(h2, encoding="utf-8"); print("menú", fn)
