# -*- coding: utf-8 -*-
"""Empresas v2: portada con flota, sectores con vehículos y muestra de la plataforma.
Parche idempotente sobre empresas.html (no usa build.py)."""
import re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
f = R / "empresas.html"
h = f.read_text(encoding="utf-8")

HERO = '''<section class="x-fhero" aria-label="Limpieza de vehículos para empresas">
 <div class="x-fh-stage">
  <picture><source media="(max-width:700px)" srcset="img/flota-empresas-m.webp"><img class="x-fh-img" src="img/flota-empresas.webp" width="1493" height="640" alt="Flota de vehículos de empresa limpia en una campa: turismos, autobús, cabeza tractora, furgoneta y autocaravana" fetchpriority="high"></picture>
  <i class="x-fh-shade" aria-hidden="true"></i><i class="x-fh-scan" aria-hidden="true"></i>
  <div class="x-hs" style="left:49%;top:50%"><i></i><span>Autobús · <b>Interior hecho ✓</b></span></div>
  <div class="x-hs up" style="left:61%;top:43%"><i></i><span>Cabeza tractora · <b>Cabina y litera ✓</b></span></div>
  <div class="x-hs" style="left:73.5%;top:56%"><i></i><span>Furgoneta · <b>En curso…</b></span></div>
  <div class="x-hs up" style="left:88%;top:47%"><i></i><span>Autocaravana · <b>Ozono ✓</b></span></div>
  <div class="x-fh-live" aria-hidden="true"><b>Flota hoy</b><span><em>6</em> vehículos</span><span><em>5</em> limpios</span><span><em>0</em> incidencias</span></div>
 </div>
 <div class="x-fh-copy"><div class="wrap">
  <div class="crumbs"><a href="index.html">Inicio</a> › Empresas</div>
  <p class="kick">Empresas y flotas</p>
  <h1>Limpieza de vehículos para empresas</h1>
  <p class="lead">Un solo proveedor de limpieza profesional para toda vuestra flota: turismos, furgonetas, camiones, autobuses y autocaravanas. Vamos a vuestra base y cada vehículo queda registrado con fotos.</p>
  <div class="x-fh-btns"><a class="btn b-gold" href="#propuesta">Pedir propuesta</a><a class="btn b-ghost" href="#plataforma">Ver cómo lo seguís</a></div>
 </div></div>
</section>'''

SECT = [("limpieza-alquiler-autocaravanas.html","Alquiler de autocaravanas","Entre alquileres, a tiempo y documentado.","img/v-autocaravana.webp",""),
        ("limpieza-concesionarios.html","Concesionarios y compraventa","Listos para exposición y entrega.","img/veh/suv.webp",""),
        ("limpieza-rent-a-car-renting.html","Rent a car y renting","Rotación rápida y devoluciones sin cargos.","img/veh/coche-mediano.webp",""),
        ("flotas.html","Flotas de furgonetas y coches","Reparto, comerciales y servicios.","img/v-furgoneta.webp",""),
        ("cabezas-tractoras.html","Cabezas tractoras y camiones","Cabina y litera, la casa del conductor.","img/veh/cabeza-tractora.webp",""),
        ("limpieza-autobuses.html","Autobuses y autocares","Asientos, pasillo y cristales.","img/veh/autobus.webp",""),
        ("limpieza-vtc-taxi.html","VTC y taxi","Cada pasajero lo nota.","img/veh/coche-pequeno.webp",""),
        ("limpieza-autoescuelas.html","Autoescuelas","Higiene para cada alumno.","img/veh/coche-mediano.webp"," fl")]
cards = "".join(f'<a class="x-sec rv" href="{u}"><span class="x-sec-v"><img class="{c.strip()}" src="{img}" alt="" loading="lazy"></span><b>{t}</b><span class="x-sec-t">{d}</span><span class="x-sec-m">Ver más ›</span></a>' for u,t,d,img,c in SECT)
SECTORS = f'<section class="band x-secband"><div class="wrap"><p class="kick">Sectores</p><h2>Trabajamos con</h2><div class="orn">✦</div><div class="x-secs">{cards}</div></div></section>'

tabs = [("flota","Flota","Estado de cada vehículo"),("hist","Historial","Fotos de cada limpieza"),("alb","Albaranes","Firmados, sin papeles"),("inc","Incidencias","Detectadas y avisadas"),("equipo","Equipo","Accesos y permisos")]
tabhtml = "".join(f'<button type="button" class="x-pt{" on" if i==0 else ""}" data-p="{k}"><b>{t}</b><span>{s}</span><i class="bar"></i></button>' for i,(k,t,s) in enumerate(tabs))

PLAT = '''<section class="band x-app x-plat" id="plataforma"><i class="x-gridbg" aria-hidden="true"></i><div class="wrap" style="position:relative;z-index:2">
 <div style="text-align:center;max-width:780px;margin:0 auto 30px"><p class="kick">Para empresas</p><h2>Limpieza profesional con control total</h2><p>Detrás de cada limpieza hay una plataforma propia. Así es vuestra área de empresa: cada vehículo, cada servicio y cada incidencia, registrados y a un clic.</p></div>
 <div class="x-portal">
  <div class="x-pbar" aria-hidden="true"><i></i><i></i><i></i><span>Área de empresa · Efecto Mariposa</span></div>
  <div class="x-pbody">
   <nav class="x-ptabs" aria-label="Partes del área de empresa">TABS</nav>
   <div class="x-ppanes">
    <div class="x-pp on" data-p="flota">
     <div class="x-kpis"><div><em data-n="24">24</em><span>Vehículos</span></div><div><em data-n="38">38</em><span>Limpiezas este mes</span></div><div><em data-n="2">2</em><span>Incidencias avisadas</span></div><div><em>Jue 18</em><span>Próxima visita</span></div></div>
     <table class="x-tbl"><thead><tr><th>Vehículo</th><th>Matrícula</th><th>Última limpieza</th><th>Estado</th></tr></thead><tbody>
      <tr><td>Autocaravana integral</td><td>•••• KMB</td><td>Hoy, 10:40</td><td><span class="x-pill">Limpia</span></td></tr>
      <tr><td>Furgoneta de reparto</td><td>•••• LTR</td><td>Hoy, 11:55</td><td><span class="x-pill g">En curso</span></td></tr>
      <tr><td>Cabeza tractora</td><td>•••• HZD</td><td>Ayer</td><td><span class="x-pill">Limpia</span></td></tr>
      <tr><td>Autobús 55 plazas</td><td>•••• JPF</td><td>Lun 14</td><td><span class="x-pill">Limpia</span></td></tr>
      <tr><td>Turismo comercial</td><td>•••• MCX</td><td>Programada</td><td><span class="x-pill b">Jue 18</span></td></tr>
     </tbody></table>
    </div>
    <div class="x-pp" data-p="hist">
     <div class="x-ph-head"><div><b>Autocaravana integral</b><span>•••• KMB · 7 limpiezas registradas</span></div><span class="x-pill">Al día</span></div>
     <ol class="x-tl">
      <li><time>Hoy</time><div><b>Limpieza intensiva + ozono</b><span>Interior completo, tapicerías y tratamiento de olores.</span><div class="x-thumbs"><figure style="background-image:url(img/antes-salon.webp)"><figcaption>Antes</figcaption></figure><figure style="background-image:url(img/despues-salon.webp)"><figcaption>Después</figcaption></figure><figure style="background-image:url(img/ozono.webp)"><figcaption>Ozono</figcaption></figure></div></div></li>
      <li><time>3 nov</time><div><b>Limpieza estándar entre alquileres</b><span>Interior y exterior. Albarán firmado.</span><div class="x-thumbs"><figure style="background-image:url(img/limpieza-interior.webp)"><figcaption>Interior</figcaption></figure><figure style="background-image:url(img/exterior.webp)"><figcaption>Exterior</figcaption></figure></div></div></li>
      <li><time>12 oct</time><div><b>Tapicerías</b><span>Sofá y cojines del salón.</span></div></li>
     </ol>
    </div>
    <div class="x-pp" data-p="alb">
     <div class="x-alb">
      <div class="x-alb-h"><div><b>Albarán nº 2026-0148</b><span>Martes · base de la empresa</span></div><img src="img/logo.webp" alt="" width="54" height="54"></div>
      <table class="x-tbl sm"><tbody><tr><td>Autocaravana integral · •••• KMB</td><td>Intensiva + ozono</td></tr><tr><td>Furgoneta · •••• LTR</td><td>Estándar</td></tr><tr><td>Cabeza tractora · •••• HZD</td><td>Cabina y litera</td></tr></tbody></table>
      <p class="x-alb-n">Fotos de cada vehículo adjuntas · Sin precios: la facturación va aparte, solo para quien tenga permiso.</p>
      <div class="x-alb-f"><svg class="x-sig" viewBox="0 0 220 60" aria-hidden="true"><path d="M8 42c18-26 30-30 34-16s-6 22 4 10 22-30 30-18-8 26 6 14 18-18 26-8 10 10 24 0 30-14 46-6" fill="none" stroke="#18264f" stroke-width="2.4" stroke-linecap="round"/></svg><div><b>Firmado por el responsable</b><span>Desde el móvil · 12:42 <span class="x-pill">Confirmado</span></span></div></div>
     </div>
    </div>
    <div class="x-pp" data-p="inc">
     <div class="x-incs">
      <article><figure style="background-image:url(img/tapiceria.webp)"></figure><div><span class="x-pill g">Avisado</span><b>Mancha en tapicería trasera</b><span>Furgoneta · •••• LTR · detectada antes de limpiar. Foto y nota enviadas al responsable.</span></div></article>
      <article><figure style="background-image:url(img/exterior.webp)"></figure><div><span class="x-pill r">Registrado a la llegada</span><b>Arañazo en paragolpes</b><span>Turismo · •••• MCX · ya estaba al llegar. Queda con foto y hora para vuestro control.</span></div></article>
     </div>
    </div>
    <div class="x-pp" data-p="equipo">
     <ul class="x-roles">
      <li><b>Responsable de flota</b><span>Ve todo: vehículos, historial, albaranes y facturas.</span><span class="x-pill">Todo</span></li>
      <li><b>Coordinador / jefe de base</b><span>Ve vehículos, fotos, albaranes e incidencias. Sin facturas.</span><span class="x-pill g">Sin facturas</span></li>
      <li><b>Administración</b><span>Facturas y albaranes para contabilidad.</span><span class="x-pill b">Facturación</span></li>
     </ul>
     <p class="x-pnote">Cada persona entra con su propio acceso. Vosotros decidís quién ve qué.</p>
    </div>
   </div>
  </div>
 </div>
 <p class="x-note">Imágenes de ejemplo de la plataforma. Los datos de cada empresa son privados y solo los ve su equipo.</p>
 <div class="x-feats">
  <article><b>Registro por matrícula</b><span>Cada vehículo con su historial de limpiezas, fotos e incidencias detectadas.</span></article>
  <article><b>Albarán digital firmado</b><span>Confirmáis cada servicio desde el móvil o en persona, sin papeles.</span></article>
  <article><b>Área de empresa</b><span>Acceso para vuestro equipo con permisos: responsable con facturas, coordinador sin ellas.</span></article>
  <article><b>Equipo autónomo</b><span>Llevamos generador y depósito de agua: limpiamos en vuestra base, nave o campa sin depender de vuestras tomas.</span></article>
 </div>
</div></section>'''.replace("TABS", tabhtml)

def swap(html, start_pat, new):
    m = re.search(start_pat, html)
    assert m, start_pat
    s = m.start(); e = html.index("</section>", s) + len("</section>")
    return html[:s] + new + html[e:]

h = swap(h, r'<section class="(band pagehead x-dark|x-fhero)"', HERO)
h = swap(h, r'<section class="band( x-secband)?"><div class="wrap"><p class="kick">Sectores', SECTORS)
h = swap(h, r'<section class="band x-app[^"]*"', PLAT)
f.write_text(h, encoding="utf-8")
print("ok")
