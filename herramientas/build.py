#!/usr/bin/env python3
"""Genera las páginas de la web de Efecto Mariposa Clean a partir de una plantilla común."""
import json, pathlib

SITE = "https://www.efectomariposaclean.es/"
WA_TXT = "614 065 526"
TEL2 = "624 02 29 98"
MAIL = "efectomariposaclean@gmail.com"
TOWNS = ["San Martín de la Vega","Madrid capital","Valdemoro","Pinto","Ciempozuelos","Getafe","Parla","Aranjuez","Rivas-Vaciamadrid","Arganda del Rey","Alcalá de Henares","Torrejón de Ardoz","Las Rozas","Majadahonda","Pozuelo de Alarcón","Boadilla del Monte","Villaviciosa de Odón",
         "Móstoles","Alcorcón","Alcobendas","San Sebastián de los Reyes","Torrelodones","Collado Villalba"]
NAV = [("index.html","Inicio"),("servicios.html","Servicios"),("bonos.html","Bonos"),
       ("tarjeta-regalo.html","Tarjeta regalo"),("colaboradores.html","Gana dinero"),("flotas.html","Flotas"),("sobre-nosotros.html","Nosotros"),
       ("presupuesto.html","Calcular precio"),("https://efectomariposaclean-create.github.io/em-operaciones/cliente.html#entrar","Área de clientes")]

BUSINESS = {"@context":"https://schema.org","@type":"LocalBusiness","name":"Efecto Mariposa Clean",
 "slogan":"Cuidamos tu hogar sobre ruedas","url":SITE,"telephone":["+34614065526","+34624022998"],"email":MAIL,
 "description":"Limpieza profesional de autocaravanas, campers y caravanas en la Comunidad de Madrid: interior, exterior, tapicerías y ozono.",
 "priceRange":"149 € - 618 €","areaServed":TOWNS,
 "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"09:00","closes":"18:00"},
  {"@type":"OpeningHoursSpecification","dayOfWeek":"Saturday","opens":"09:00","closes":"14:00"}],
 "sameAs":["https://www.instagram.com/efectomariposaclean","https://www.tiktok.com/@efectomariposaclean"]}

WA_SVG = '<svg viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.8-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .1-1.2c0-.1-.2-.2-.5-.3z"/></svg>'

def faq_ld(faqs):
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}

def faq_html(faqs):
    return "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in faqs)

def page(fn, title, desc, body, ld=(), active=None):
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (BUSINESS,)+tuple(ld))
    links = "".join(f'<a {"data-area " if h.startswith("http") else ""}{"class=only-m " if i>=7 else ""}href="{h}"{" aria-current=page" if h==(active or fn) else ""}>{t}</a>' for i,(h,t) in enumerate(NAV))
    canon = SITE + ("" if fn=="index.html" else fn.replace(".html",""))
    html = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:type" content="website"><meta property="og:locale" content="es_ES"><meta property="og:image" content="{SITE}img/banner.webp">
<link rel="canonical" href="{canon}">
<link rel="icon" href="img/logo.webp">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600&family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Manrope:wght@400;500;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/site.css?v=20261128b">
{lds}
</head>
<body>
<header>
 <nav class="nav" aria-label="Principal">
  <a class="brand" href="index.html"><img src="img/logo.webp" alt="Logotipo de Efecto Mariposa Clean" width="533" height="366"><span>Efecto Mariposa Clean<small>Cuidamos tu hogar sobre ruedas</small></span></a>
  <div class="links" id="links">{links}</div>
  <a class="btn b-ghost area-btn" data-area="" href="https://efectomariposaclean-create.github.io/em-operaciones/cliente.html#entrar">Área de clientes</a>
  <a class="btn b-gold" href="presupuesto.html">Calcular precio</a>
  <button class="menu-btn" id="menuBtn" aria-label="Abrir menú" aria-expanded="false" aria-controls="links"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
 </nav>
</header>
<main>
{body}
{CONTACT}
</main>
<footer>
 <div class="fgrid">
  <div><img class="flogo" src="img/logo.webp" alt="" aria-hidden="true"><p style="margin:0;max-width:32ch">Limpieza profesional de autocaravanas, campers y caravanas en la Comunidad de Madrid.</p></div>
  <div><h4>Servicios</h4><a href="colaboradores.html">Gana dinero extra</a><a href="servicios.html">Niveles de limpieza</a><a href="limpieza-coches.html">Coches y SUV</a><a href="tratamiento-ozono.html">Tratamiento de ozono</a><a href="bonos.html">Bonos de mantenimiento</a><a href="tarjeta-regalo.html">Tarjeta regalo</a></div>
  <div><h4>Zonas</h4><a href="limpieza-autocaravanas-madrid.html">Autocaravanas en Madrid</a><a href="limpieza-camper-madrid.html">Campers en Madrid</a><a href="flotas.html">Flotas y empresas</a><a href="cabezas-tractoras.html">Cabezas tractoras y camiones</a></div>
  <div><h4>Contacto</h4><a data-wa="" href="#" target="_blank" rel="noopener">WhatsApp {WA_TXT}</a><a href="tel:+34614065526">Empresa {WA_TXT}</a><a href="tel:+34624022998">Directo {TEL2}</a><a href="mailto:{MAIL}">{MAIL}</a><span style="display:block;padding:4px 0">L–V 9:00–18:00 · S 9:00–14:00</span></div>
 </div>
 <div class="fbot"><span>© 2026 Efecto Mariposa Clean · Comunidad de Madrid</span><span>Limpieza profunda · sin reparaciones, chapa ni pulidos · <a href="privacidad.html" style="display:inline">Privacidad</a></span></div>
</footer>
<a class="wa" data-wa="Hola, quería información sobre la limpieza de mi vehículo." href="#" target="_blank" rel="noopener" aria-label="Escribir por WhatsApp">{WA_SVG}</a>
<script src="js/site.js?v=20261128b"></script>
</body>
</html>
"""
    pathlib.Path(fn).write_text(html, encoding="utf-8")

CONTACT = f"""<section class="band contact" id="contacto">
 <img class="wm" src="img/marca-agua.webp" alt="" aria-hidden="true">
 <div class="wrap center">
  <p class="kick">Contacto</p><h2>Hablemos de tu hogar sobre ruedas</h2><div class="orn">✦</div>
  <p class="lead">Mándanos dos o tres fotos por WhatsApp y te decimos el nivel de limpieza que necesita y su precio exacto.</p>
  <div class="ways">
   <a class="way" data-wa="Hola, os mando fotos de mi vehículo para un presupuesto." href="#" target="_blank" rel="noopener"><b>WhatsApp</b><span>{WA_TXT}</span></a>
   <a class="way" href="tel:+34614065526"><b>Teléfono empresa</b><span>{WA_TXT}</span></a>
   <a class="way" href="tel:+34624022998"><b>Teléfono directo</b><span>{TEL2}</span></a>
   <a class="way" href="mailto:{MAIL}"><b>Email</b><span>{MAIL}</span></a>
   <a class="way" href="https://www.instagram.com/efectomariposaclean" target="_blank" rel="noopener"><b>Instagram</b><span>@efectomariposaclean</span></a>
   <a class="way" href="https://www.tiktok.com/@efectomariposaclean" target="_blank" rel="noopener"><b>TikTok</b><span>@efectomariposaclean</span></a>
  </div>
 </div>
</section>"""

def head(kick, h1, lead, crumbs):
    return f"""<section class="band pagehead"><img class="wm" src="img/marca-agua.webp" alt="" aria-hidden="true"><div class="wrap" style="position:relative">
 <div class="crumbs"><a href="index.html">Inicio</a> › {crumbs}</div><p class="kick">{kick}</p><h1>{h1}</h1><p class="lead">{lead}</p></div></section>"""

LEVELS = """<div class="levels">
 <article class="lv rv"><p class="kick" style="margin:0">Para mantener</p><h3>Mantenimiento</h3><div class="price"><small>desde</small> 149 €</div>
  <p class="for">Ya está limpia y quieres que siga así</p>
  <ul class="ticks"><li>Aspirado y superficies</li><li>Cocina y baño</li><li>Cabina, suelos y cristales accesibles</li><li class="no">Sin desmontajes ni extracción</li></ul>
  <p class="time">Para clientes habituales, tras su primera limpieza (máx. 60 días entre visitas)</p></article>
 <article class="lv rec rv"><span class="badge">La más pedida</span><h3>Estándar</h3><div class="price"><small>desde</small> 199 €</div>
  <p class="for">Vehículo cuidado que necesita su limpieza completa</p>
  <ul class="ticks"><li>Salón, cocina, baño y dormitorio</li><li>Suelos y cristales por dentro</li><li>Manchas habituales y huecos accesibles</li><li>Limpieza normal del frigorífico incluida</li></ul>
  <p class="time">De 4 a 5 h según tamaño y estado</p></article>
 <article class="lv rv"><p class="kick" style="margin:0">A fondo</p><h3>Intensivo</h3><div class="price"><small>desde</small> 349 €</div>
  <p class="for">Meses sin limpiar, mascotas, manchas u olores</p>
  <ul class="ticks"><li>Todo lo de la estándar, más a fondo</li><li>Tapicerías incluidas</li><li>Ozono incluido</li><li>Desmontaje de asientos cuando es posible y seguro</li></ul>
  <p class="time">De 6 a 8 h · lo revisamos antes contigo</p></article>
</div>
<p class="note" style="margin-top:14px">Precios de limpieza interior para mini camper, IVA incluido. El exterior básico se suma desde 49 €.</p>"""

QUIZ = """<div class="quiz rv" id="quiz"><img class="wm" src="img/marca-agua.webp" alt="" aria-hidden="true">
 <div class="qbar" id="qbar"></div>
 <div class="qstep"><h3>¿Cuántas veces al año sacas tu vehículo?</h3><div class="qopts">
  <button type="button" data-q="uso" data-v="una">Solo necesito una limpieza<span>Para venderla, estrenarla o un viaje</span></button>
  <button type="button" data-q="uso" data-v="poco">En vacaciones<span>Verano, Semana Santa y algún puente</span></button>
  <button type="button" data-q="uso" data-v="fines">Varios fines de semana<span>Salgo a menudo durante el año</span></button>
  <button type="button" data-q="uso" data-v="mucho">Muchísimo<span>Viajo mucho, trabajo en ruta o la alquilo</span></button></div></div>
 <div class="qstep"><h3>¿Cuándo fue su última limpieza a fondo?</h3><div class="qopts">
  <button type="button" data-q="ultima" data-v="poco">Hace menos de 6 meses<span>Está bastante cuidada</span></button>
  <button type="button" data-q="ultima" data-v="mucho">Hace más de 6 meses<span>O no lo recuerdo</span></button></div></div>
 <div class="qstep"><h3>¿Viajan mascotas o hay manchas u olores?</h3><div class="qopts">
  <button type="button" data-q="extra" data-v="si">Sí<span>Pelos, manchas en tapicería u olor a cerrado</span></button>
  <button type="button" data-q="extra" data-v="no">No<span>Nada especial</span></button></div></div>
 <div class="qstep"><div class="qres"><div id="qout"></div><div class="cta" style="justify-content:flex-start"><a class="btn b-gold" id="qgo" href="presupuesto.html">Ver mi precio</a><button class="btn b-ghost" type="button" data-restart>Empezar de nuevo</button></div></div></div>
</div>"""

CON = ["Google","Instagram","TikTok","Facebook","Recomendación","Caravaning K2","Colaborador","Folleto o QR","Ya soy cliente","Otros"]
AREA = "https://efectomariposaclean-create.github.io/em-operaciones/cliente.html"
PROMO = """<section class="promo-band"><div class="wrap promo-in"><div><p class="kick" style="color:var(--goldL);margin:0">Área de clientes</p><h2 style="margin:4px 0 6px">Crea tu cuenta y llévate un 10 % en tu primer servicio</h2><p style="margin:0;color:#d4d7e2">Sigue tus presupuestos, sube fotos, guarda tus bonos y vales regalo y recibe ofertas exclusivas. Para servicios desde 150 €, no acumulable.</p></div><div class="cta" style="margin:0"><a class="btn b-gold" data-area="" href="https://efectomariposaclean-create.github.io/em-operaciones/cliente.html#registro">Crear mi cuenta</a><a class="btn b-ghost" style="color:#f3eee3" data-area="" href="https://efectomariposaclean-create.github.io/em-operaciones/cliente.html#entrar">Ya tengo cuenta</a></div></div></section>"""
STRIP = '<div class="strip" aria-label="Municipios donde trabajamos"><div class="track">' + ("".join(f"<span>{t}</span>" for t in TOWNS))*2 + "</div></div>"

PROCESS = """<ol class="proc">
 <li><h3>Nos escribes</h3><p>Por WhatsApp, teléfono o con la calculadora, y nos cuentas qué vehículo tienes.</p></li>
 <li><h3>Fotos y presupuesto</h3><p>Con dos o tres fotos te confirmamos el nivel de limpieza y el precio, sin compromiso.</p></li>
 <li><h3>Limpiamos</h3><p>Vamos con todo el equipo a tu ubicación en la Comunidad de Madrid, o en nuestro recinto de Alcalá de Henares con cita.</p></li>
 <li><h3>Entrega revisada</h3><p>La repasamos contigo y te la devolvemos limpia, desinfectada y lista para viajar.</p></li>
</ol>"""

FAQ_HOME = [
 ("¿Venís a donde está la autocaravana?","Sí. Limpiamos a domicilio en la Comunidad de Madrid (suplemento del 10 %) o en nuestro recinto de Alcalá de Henares con cita previa."),
 ("¿Cuánto cuesta limpiar una autocaravana?","El interior estándar va de 199 € (mini camper) a 309 € (integral), IVA incluido. Con exterior básico, de 248 € a 418 €. Calcula el tuyo en la página de presupuesto."),
 ("¿Qué diferencia hay entre estándar e intensivo?","La estándar es una limpieza completa y detallada. La intensiva añade extracción de tapicerías, manchas difíciles, recovecos y frigorífico a fondo; es la recomendada si hace tiempo que no se limpia o viajan mascotas."),
 ("¿Hacéis solo el exterior?","El exterior siempre complementa a una limpieza interior."),
 ("¿Hacéis reparaciones, pulidos o chapa?","No. Somos especialistas en limpieza profunda: no hacemos reparaciones, chapa y pintura, pulidos, cerámicos ni restauración de carrocería. Tampoco garantizamos eliminar manchas permanentes."),
 ("¿Hay suplemento por antigüedad?","En limpiezas estándar e intensivas, +10 % de 5 a 10 años y +25 % a partir de 10 años. El mantenimiento no lleva suplemento.")]

# ---------------- INICIO ----------------
page("index.html","Limpieza de autocaravanas y campers en Madrid | Efecto Mariposa Clean",
 "Limpieza profesional de autocaravanas, campers y caravanas en Madrid: mantenimiento, estándar e intensiva, exterior, tapicerías y ozono. Calcula tu precio al momento.",
f"""<section class="band hero"><div class="wrap hero-grid">
 <div class="rv"><p class="kick">Limpieza profesional · Comunidad de Madrid</p>
  <h1>Limpieza de autocaravanas, campers y caravanas en Madrid</h1>
  <p class="tag">Cuidamos tu hogar sobre ruedas</p>
  <p class="lead">Dejamos tu vehículo impecable por dentro y por fuera para que el próximo viaje empiece como se merece. Precio claro al momento y tres niveles de limpieza para cada necesidad.</p>
  <div class="cta"><a class="btn b-gold" href="presupuesto.html">Calcula tu precio en 1 minuto</a><a class="btn b-ghost" href="#recomendador">¿Qué limpieza necesito?</a></div>
  <ul class="trust"><li>A domicilio o con cita</li><li>Precios cerrados con IVA</li><li>Ozono y tapicerías</li><li>Bonos con hasta un 12 % menos</li></ul></div>
 <div class="collage rv"><img class="wm" src="img/marca-agua.webp" alt="" aria-hidden="true">
  <div class="ph ph1"><img src="img/exterior.webp" alt="Lavado exterior profesional de una autocaravana" width="1100" height="1100"></div>
  <div class="ph ph2"><img src="img/interior.webp" alt="Interior de autocaravana limpio" width="1100" height="1100" loading="lazy"></div>
  <div class="ptag"><span>Interior desde</span><b>149 €</b><span>IVA incluido</span></div></div>
</div></section>
{STRIP}
{PROMO}
<section class="band"><div class="wrap">
 <p class="kick">Elige tu vehículo</p><h2>Trabajamos con todo tipo de casas sobre ruedas</h2><div class="orn">✦</div>
 <div class="grid">
  <a class="card rv" href="presupuesto.html#v-cmed" style="text-decoration:none"><figure class="contain"><img src="img/v-camper.webp" alt="Camper, furgoneta camperizada" loading="lazy"></figure><div class="in"><h3>Camper</h3><p>Mini, mediana o gran camper.</p><div class="price"><small>Interior desde</small> 149 €</div><span class="more">Calcular precio →</span></div></a>
  <a class="card rv" href="presupuesto.html#v-carp" style="text-decoration:none"><figure class="contain"><img src="img/v-caravana.webp" alt="Caravana" loading="lazy"></figure><div class="in"><h3>Caravana</h3><p>Pequeña o grande.</p><div class="price"><small>Interior desde</small> 169 €</div><span class="more">Calcular precio →</span></div></a>
  <a class="card rv" href="presupuesto.html#v-perf" style="text-decoration:none"><figure class="contain"><img src="img/v-autocaravana.webp" alt="Autocaravana" loading="lazy"></figure><div class="in"><h3>Autocaravana</h3><p>Perfilada, capuchina o integral.</p><div class="price"><small>Interior desde</small> 189 €</div><span class="more">Calcular precio →</span></div></a>
 </div></div></section>
<section class="band alt"><div class="wrap">
 <p class="kick">Niveles de limpieza</p><h2>Tres niveles, una limpieza para cada momento</h2><div class="orn">✦</div>
 <p class="lead">No todas las autocaravanas necesitan lo mismo. Elige según cómo está la tuya, o deja que te recomendemos.</p>
 {LEVELS}
 <div class="cta"><a class="btn b-navy" href="servicios.html">Ver qué incluye cada servicio</a></div>
</div></section>
<section class="band" id="recomendador"><div class="wrap">
 <p class="kick">Recomendador</p><h2>¿Qué limpieza necesita tu vehículo?</h2>
 <p class="lead">Tres preguntas y te decimos qué te conviene: limpieza suelta o bono, y qué nivel.</p>
 {QUIZ}
</div></section>
<section class="band alt"><div class="wrap split">
 <div class="rv"><p class="kick">Extras</p><h2>Ozono, tapicerías y colchones</h2><div class="orn">✦</div>
  <p class="lead">Añade lo que necesites: ozono contra olores (49 €, incluido en la intensiva), tapicerías, colchones, recuperación de plásticos exteriores y frigorífico con exceso de suciedad.</p>
  <div class="cta"><a class="btn b-navy" href="tratamiento-ozono.html">Tratamiento de ozono</a><a class="btn b-ghost" href="servicios.html#extras">Todos los extras</a></div></div>
 <figure class="rv"><img src="img/ozono.webp" alt="Tratamiento de ozono en el interior de una autocaravana" loading="lazy"></figure>
</div></section>
<section class="banner"><img src="img/banner.webp" alt="Efecto Mariposa Clean: limpieza profesional a domicilio de autocaravanas" width="1800" height="600" loading="lazy"></section>
<section class="band"><div class="wrap split rev">
 <div class="rv"><p class="kick">Bonos de mantenimiento</p><h2>Siempre lista para el próximo viaje</h2><div class="orn">✦</div>
  <p class="lead">Elige 2, 4 o 6 limpiezas al año para tu autocaravana, camper, caravana o coche. Ahorras hasta un 12 %, pagas la mitad al contratar y el resto en cada visita, sin intereses.</p>
  <div class="cta"><a class="btn b-gold" href="bonos.html">Ver bonos</a><a class="btn b-ghost" href="tarjeta-regalo.html">Regalar una limpieza</a></div></div>
 <figure class="rv"><img src="img/tapiceria.webp" alt="Limpieza de tapicería de autocaravana" loading="lazy"></figure>
</div></section>
<section class="promo-band"><div class="wrap promo-in"><div><p class="kick" style="color:var(--goldL);margin:0">Programa de colaboradores</p><h2 style="margin:4px 0 6px">¿Conoces a alguien que tenga que limpiar su vehículo? Gana dinero extra</h2><p style="margin:0;opacity:.9">Coche, furgoneta, autocaravana o camper: recomiéndanos y llévate hasta un 15 % de lo que facturen. Sin invertir nada.</p></div><a class="btn b-gold" href="colaboradores.html">Ver cómo funciona</a></div></section>
<section class="band alt"><div class="wrap"><p class="kick">Cómo trabajamos</p><h2>Sencillo de principio a fin</h2>{PROCESS}</div></section>
<section class="band"><div class="wrap split" style="align-items:start">
 <div><p class="kick">Zona de servicio</p><h2>Comunidad de Madrid</h2><p class="lead">Madrid capital y municipios cercanos. Si el tuyo no aparece, pregúntanos.</p>
  <ul class="towns">{"".join(f"<li>{t}</li>" for t in TOWNS)}</ul><p class="note" style="margin-top:18px">Lunes a viernes de 9:00 a 18:00 · Sábados de 9:00 a 14:00</p></div>
 <div><p class="kick">Preguntas frecuentes</p><h2>Lo que más nos preguntan</h2>{faq_html(FAQ_HOME)}</div>
</div></section>""", ld=(faq_ld(FAQ_HOME),))

# ---------------- SERVICIOS ----------------
EXTRAS_T = [("Tapicería: un asiento","39 €"),("Tapicería: asientos de cabina","69 €"),("Tapicería: cuatro plazas","129 €"),("Colchón individual","69 €"),("Colchón doble","99 €"),("Ozono (incluido en la intensiva)","49 €"),("Recuperación e hidratación de plásticos exteriores","59 €"),("Frigorífico con exceso de suciedad","24,20 €")]
CMP = [("Aspirado, superficies y cristales accesibles",1,1,1),("Cocina, baño y cabina",1,1,1),("Mayor detalle y huecos accesibles",0,1,1),("Manchas habituales",0,1,1),
       ("Tapicerías incluidas",0,0,1),("Ozono incluido",0,0,1),("Más a fondo: manchas difíciles y recovecos",0,0,1),("Desmontaje de asientos cuando es posible y seguro",0,0,1)]
FAQ_SERV = [("¿Qué nivel de limpieza necesito?","Si está cuidada, estándar. Si hace más de seis meses de la última limpieza a fondo, viajan mascotas o hay manchas u olores, intensiva. El mantenimiento es para mantenerla entre limpiezas, como máximo cada 60 días."),
 ("¿El exterior se puede contratar solo?","No, el exterior siempre complementa a una limpieza interior."),
 ("¿Qué no incluye?","No hacemos reparaciones ni garantizamos eliminar manchas permanentes. La suciedad extraordinaria se valora antes.")]
page("servicios.html","Servicios de limpieza de autocaravanas y campers | Efecto Mariposa Clean",
 "Qué incluye cada limpieza: mantenimiento, estándar e intensiva, exterior básico e intensivo, ozono, tapicerías y colchones. Precios con IVA y cuál te recomendamos.",
 head("Servicios","Qué incluye cada limpieza","Tres niveles de limpieza interior, dos de exterior y extras a medida. Aquí ves qué incluye cada uno y cuál te recomendamos según cómo uses tu vehículo.","Servicios") + f"""
<section class="band"><div class="wrap"><p class="kick">Limpieza interior</p><h2>Elige el nivel</h2><div class="orn">✦</div>{LEVELS}</div></section>
<section class="band alt"><div class="wrap"><p class="kick">Comparativa</p><h2>Qué incluye cada nivel</h2>
 <div class="scroll" style="margin-top:24px"><table><thead><tr><th>Incluye</th><th style="text-align:center">Mantenimiento</th><th style="text-align:center">Estándar</th><th style="text-align:center">Intensivo</th></tr></thead><tbody>
 {"".join(f'<tr><td style="white-space:normal">{n}</td>' + "".join(f'<td class="c">{"<span class=y>✓</span>" if x else "<span class=n>–</span>"}</td>' for x in (a,b,c)) + "</tr>" for n,a,b,c in CMP)}
 <tr><td>Tiempo orientativo</td><td class="c">~2 h</td><td class="c">4–5 h</td><td class="c">6–8 h</td></tr></tbody></table></div></div></section>
<section class="band"><div class="wrap"><p class="kick">Para cada cliente</p><h2>¿Cuál te recomendamos?</h2><div class="orn">✦</div>
 <div class="grid">
  <article class="card rv"><div class="in"><span class="badge">Vacaciones</span><h3>La usas en verano y algún puente</h3><p>Una <b>estándar</b> antes de la temporada y otra al guardarla. Con el bono Escapadas ahorras un 7 %.</p><a class="more" href="presupuesto.html#bono-escapadas-estandar">Calcular →</a></div></article>
  <article class="card rv"><div class="in"><span class="badge">Mascotas</span><h3>Viajas con perro o gato</h3><p>Empieza por una <b>intensiva</b> con extracción de tapicerías, y añade <b>ozono</b> si queda olor.</p><a class="more" href="presupuesto.html#suelta-int-ozono">Calcular →</a></div></article>
  <article class="card rv"><div class="in"><span class="badge">Compra o venta</span><h3>La vas a vender o la acabas de comprar</h3><p>Una <b>intensiva</b> con exterior: es la que mejor la presenta y la deja como el primer día.</p><a class="more" href="presupuesto.html#suelta-int">Calcular →</a></div></article>
  <article class="card rv"><div class="in"><span class="badge">Uso intensivo</span><h3>Viajas mucho, trabajas en ruta o la alquilas</h3><p>El bono <b>Siempre a punto</b>: dos limpiezas a fondo y cuatro mantenimientos, un 12 % menos.</p><a class="more" href="presupuesto.html#bono-siempre-estandar">Calcular →</a></div></article>
 </div></div></section>

<section class="band"><div class="wrap split" style="align-items:start">
 <div><p class="kick">Lo que hacemos</p><h2>Limpieza profunda, de verdad</h2><div class="orn">✦</div>
  <ul class="ticks"><li>Limpieza interior a fondo: cabina, vivienda, cocina, baño y nevera</li><li>Extracción de tapicerías, asientos y colchones</li><li>Desinfección con ozono y tratamiento de plásticos</li><li>Lavado exterior básico e intensivo</li><li>Mantenimiento periódico y bonos anuales</li></ul></div>
 <div><p class="kick">Lo que no hacemos</p><h2>Para que no haya sorpresas</h2><div class="orn">✦</div>
  <ul class="ticks"><li class="no">Reparaciones mecánicas, eléctricas o de carpintería</li><li class="no">Chapa y pintura</li><li class="no">Pulido, abrillantado o recuperación de carrocería</li><li class="no">Tratamientos cerámicos o detailing estético</li><li class="no">Garantizar la eliminación de manchas permanentes</li></ul></div>
</div></section>
<section class="band alt"><div class="wrap split">
 <div><p class="kick">Exterior</p><h2>Por fuera, también impecable</h2><div class="orn">✦</div>
  <p class="lead"><b>Exterior básico</b> (desde 49 €): lavado a presión de carrocería, cristales y llantas, y secado de todo el vehículo, techo incluido. <b>Exterior intensivo</b> (desde 89 €): más detalle con mosquitos del frontal, chorretones negros, juntas, marcos y techo con placas solares. Siempre limpieza, no reparación.</p></div>
 <figure class="rv"><img src="img/exterior.webp" alt="Lavado exterior de autocaravana" loading="lazy"></figure></div></section>
<section class="band" id="extras"><div class="wrap split rev">
 <div><p class="kick">Extras</p><h2>Tratamientos a medida</h2><div class="orn">✦</div>
  <div class="scroll"><table><tbody>{"".join(f"<tr><td>{n}</td><td>{p}</td></tr>" for n,p in EXTRAS_T)}</tbody></table></div>
  <p class="note" style="margin-top:10px">Las tapicerías y el ozono ya van incluidos en la limpieza intensiva. La limpieza normal del frigorífico va incluida siempre.</p></div>
 <figure class="rv"><img src="img/tapiceria.webp" alt="Limpieza de tapicería por extracción" loading="lazy"></figure></div></section>
<section class="band alt"><div class="wrap"><p class="kick">Tarifas</p><h2>Precios de limpieza interior</h2><p class="lead">IVA incluido, en nuestra base de San Martín de la Vega o en el recinto de Alcalá de Henares. A domicilio, +10 %.</p>
 <div class="scroll" style="margin-top:22px"><table id="tarifas"></table></div>
 <p class="note" style="margin-top:12px">*Mantenimiento solo para clientes habituales. Antigüedad en estándar e intensivo: +10 % de 5 a 10 años y +25 % a partir de 10 años. Vehículo en San Martín de la Vega: −5 %. Crea tu cuenta: −10 % en el primer servicio desde 150 € (no acumulable).</p>
 <div class="cta"><a class="btn b-gold" href="presupuesto.html">Calcular mi precio exacto</a></div>
 <h3 style="margin-top:40px">Preguntas frecuentes</h3>{faq_html(FAQ_SERV)}</div></section>""", ld=(faq_ld(FAQ_SERV),))

# ---------------- PRESUPUESTO ----------------
page("presupuesto.html","Calcula el precio de tu limpieza | Efecto Mariposa Clean",
 "Calculadora de presupuesto para limpiar tu autocaravana, camper, caravana o coche en Madrid, y bonos anuales. Precio con IVA al momento, sin crear cuenta.",
 head("Presupuesto al momento","Calcula el precio de tu limpieza","El mismo cálculo que en tu área de clientes, sin crear cuenta. Elige tu vehículo y el servicio: el precio se actualiza solo, con IVA incluido.","Presupuesto") + f"""
<section class="band"><div class="wrap">
<form class="calc" id="calc" novalidate>
 <div class="panel">
  <div class="mode4" id="tipo" role="group" aria-label="Qué quieres presupuestar">
   <button type="button" data-m="auto" aria-pressed="true">Autocaravana · camper · caravana</button><button type="button" data-m="coche" aria-pressed="false">Coche</button><button type="button" data-m="otros" aria-pressed="false">Furgoneta · camión · autobús</button><button type="button" data-m="bono" aria-pressed="false">Bono anual</button></div>
  <div id="cfg"></div>
  <div class="bcta hide" id="bonoCta"><h3 class="qh">¿Cómo se pide?</h3><p class="hint">Los bonos se piden desde tu área de clientes: van unidos a tu vehículo y ahí ves las visitas que te quedan. Crea tu cuenta en un minuto o escríbenos.</p>
   <div class="cta" style="margin:10px 0 0"><a class="btn b-gold" data-area="" href="{AREA}#registro">Crear cuenta y pedir el bono</a><a class="btn b-ghost" data-area="" href="{AREA}#entrar">Ya tengo cuenta</a></div></div>
  <div class="fdata" id="fdata">
  <fieldset><legend><em>Último paso</em>Tus datos</legend>
   <p class="hint">Te llega un correo con tu enlace para subir fotos y seguir tu solicitud. No hace falta crear cuenta.</p>
   <div class="row2">
    <div><label class="f" for="qnombre">Nombre y apellidos *</label><input type="text" id="qnombre" required autocomplete="name"></div>
    <div><label class="f" for="qtel">Teléfono *</label><input type="tel" id="qtel" required pattern="[+0-9 ()-]{{9,30}}" autocomplete="tel"></div>
    <div><label class="f" for="qemail">Correo * · ahí te llega tu enlace</label><input type="email" id="qemail" required autocomplete="email"></div>
    <div><label class="f" for="qmuni">¿Dónde está el vehículo? *</label><input type="text" id="qmuni" required list="towns" placeholder="San Martín de la Vega"><datalist id="towns">{"".join(f"<option>{t}</option>" for t in TOWNS)}</datalist></div>
    <div class="only-quote"><label class="f" for="qmodelo">Marca y modelo (opcional)</label><input type="text" id="qmodelo" placeholder="Adria Coral 670"></div>
    <div class="only-quote"><label class="f" for="qmat">Matrícula (opcional)</label><input type="text" id="qmat" placeholder="1234 ABC" style="text-transform:uppercase"></div>
    <div class="only-quote"><label class="f" for="qvale">¿Tienes un vale regalo? (opcional)</label><div style="display:flex;gap:8px"><input type="text" id="qvale" placeholder="VR2026001" style="text-transform:uppercase"><button type="button" class="btn b-ghost" id="valeb" style="min-height:50px">Comprobar</button></div><p class="note" id="valei" style="margin:6px 0 0"></p></div>
    <div><label class="f" for="conocio">¿Cómo nos has conocido?</label><select id="conocio" class="conocio"><option value="">Elige una opción</option>{"".join(f"<option>{c}</option>" for c in CON)}</select><input type="text" id="colab" class="hide colab" placeholder="Nombre o código del colaborador" style="margin-top:8px"></div>
   </div>
   <label class="f" for="qnotas" style="margin-top:14px"><span class="only-quote">¿Algo que debamos saber?</span><span class="only-otros hide">¿Cuántos vehículos y qué necesitas?</span></label><textarea id="qnotas" maxlength="600" placeholder="Manchas, olor a humedad, pelo de perro…"></textarea>
   <input type="text" id="trap" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px">
   <label class="chk" style="margin-top:12px"><input type="checkbox" id="ofer"> Quiero recibir ofertas exclusivas para clientes por correo.</label>
   <label class="chk" style="margin-top:4px"><input type="checkbox" id="priv" required> He leído y acepto la <a href="privacidad.html" target="_blank">política de privacidad</a>. *</label>
   <button class="btn b-gold" type="submit" id="sendBtn" style="width:100%;margin-top:14px">Enviar solicitud</button>
   <p class="fstatus" id="fstatus" role="alert"></p>
  </fieldset></div>
  <div class="sent hide" id="sent"><h3>¡Solicitud recibida!</h3><p>Número <b id="sentRef"></b>. Te hemos enviado un correo con tu enlace. Desde ahí puedes <b>subir fotos</b>, escribirnos y aceptar el presupuesto.</p><div class="cta" style="margin:12px 0 0"><a class="btn b-navy" id="sentLink" href="#">Subir fotos y ver mi solicitud</a></div><p class="note" style="margin:10px 0 0">Si creas tu cuenta desde tu solicitud, te aplicamos un <b>10 % en tu primer servicio</b> (desde 150 €, no acumulable).</p></div>
 </div>
 <aside class="res" aria-live="polite">
  <img class="wm" src="img/marca-agua.webp" alt="" aria-hidden="true">
  <div class="ref"><span>Presupuesto web</span><span>IVA incluido</span></div>
  <div class="vimg"><img id="vimg" src="img/v-autocaravana.webp" alt=""></div>
  <div id="head" style="font:600 22px 'Cormorant Garamond',serif"></div>
  <div class="big"><span id="total">0 €</span></div>
  <div class="note" id="base"></div>
  <dl class="lines" id="lines"></dl>
  <div class="disc hide" id="disc"></div>
  <p class="save" id="save"></p>
  <a class="btn b-gold only-quote" href="#fdata">Continuar con mis datos</a>
  <a class="btn b-wa" id="wabtn" href="#" target="_blank" rel="noopener">Enviar por WhatsApp</a>
  <button class="btn b-ghost" type="button" id="copy">Copiar</button>
  <p class="toast" id="toast"></p>
  <p class="note">Lo revisamos con tus fotos y te llamamos si algo no cuadra. Solo limpieza: no hacemos reparaciones, chapa ni pulidos.</p>
 </aside>
</form></div></section>
<section class="band alt" id="recomendador"><div class="wrap"><p class="kick">Recomendador</p><h2>¿No sabes qué elegir?</h2><p class="lead">Responde tres preguntas y lo aplicamos a tu presupuesto.</p>{QUIZ}</div></section>
{PROMO}""")

# ---------------- BONOS ----------------
FAQ_BONO = [("¿Cómo se paga un bono?","El 50 % al contratar y el resto en una cuota en cada visita, sin intereses."),
 ("¿Cuánto dura?","12 meses desde la contratación, vinculado a un vehículo."),
 ("¿Puedo cambiar una cita?","Sí, sin coste avisando con 48 horas."),
 ("¿Estándar o intensiva?","Si hace tiempo que no se limpia a fondo, hay manchas en tapicerías o viajan mascotas, intensiva. Si está cuidada, estándar.")]
page("bonos.html","Bonos de mantenimiento para autocaravanas | Efecto Mariposa Clean",
 "Bonos de 2, 4 o 6 limpiezas al año para autocaravanas, campers, caravanas y coches en Madrid. Hasta un 12 % de ahorro y pago fraccionado.",
 head("Bonos de mantenimiento","Tu autocaravana, siempre lista para el próximo viaje","Elige cuántas limpiezas quieres al año y olvídate de prepararla tú. Programamos las visitas contigo y cuidamos cada rincón por dentro y por fuera.","Bonos") + """
<section class="band"><div class="wrap" id="bonoWidget"><p class="kick">Elige tu bono</p><h2>Precio para tu vehículo</h2>
 <div class="controls"><label class="f" for="bveh" style="margin:0">Vehículo</label><select id="bveh"></select>
  <div class="seg" id="bgseg" role="group" aria-label="Gama"><button type="button" data-g="estandar" aria-pressed="true">Gama estándar</button><button type="button" data-g="intensiva" aria-pressed="false">Gama intensiva</button></div></div>
 <div class="bonos" id="bcards"></div>
 <p class="note" style="margin-top:12px">Precios finales con IVA incluido para vehículos de hasta 5 años (la antigüedad se ajusta en la calculadora). Los bonos se piden desde tu área de clientes.</p></div></section>
""" + PROMO + """
<section class="band alt"><div class="wrap split">
 <div><p class="kick">Elige tu gama</p><h2>Estándar o intensiva</h2><div class="orn">✦</div>
  <p class="lead"><b>Estándar</b>: salón, cocina, baño, dormitorio, suelos y cristales por dentro, con la limpieza normal del frigorífico incluida.</p>
  <p class="lead"><b>Intensiva</b>: todo lo de la estándar más a fondo, con tapicerías y ozono incluidos. Recomendada si hace tiempo que no se limpia o viajan mascotas.</p>
  <p class="lead"><b>Mantenimiento</b> (en Siempre a punto): aspirado, superficies, cocina, baño, cabina, suelos y cristales para mantenerla entre limpiezas.</p></div>
 <figure class="rv"><img src="img/interior.webp" alt="Interior de autocaravana tras la limpieza" loading="lazy"></figure></div></section>
<section class="band"><div class="wrap"><p class="kick">Ventajas</p><h2>Por qué un bono</h2>
 <div class="grid">
  <article class="card rv"><div class="in"><h3>Ahorras</h3><p>Hasta un 12 % frente a contratar las limpiezas sueltas.</p></div></article>
  <article class="card rv"><div class="in"><h3>Pagas poco a poco</h3><p>El 50 % al contratar y el resto en cada visita, sin intereses.</p></div></article>
  <article class="card rv"><div class="in"><h3>Prioridad</h3><p>Reservas antes que nadie, también en temporada alta.</p></div></article>
  <article class="card rv"><div class="in"><h3>10 % en extras</h3><p>Ozono, colchones o plásticos con descuento mientras el bono esté activo.</p></div></article>
 </div>
 <h3 style="margin-top:44px">Cómo funciona</h3>
 <ol class="proc"><li><h3>Escríbenos</h3><p>Cuéntanos qué vehículo tienes.</p></li><li><h3>Te recomendamos</h3><p>Con unas fotos te decimos bono y gama.</p></li><li><h3>Calendario</h3><p>Pagas el 50 % y fijamos las fechas.</p></li><li><h3>Cada visita</h3><p>Pagas tu cuota y la dejamos lista.</p></li></ol>
 <h3 style="margin-top:44px">Preguntas frecuentes</h3>""" + faq_html(FAQ_BONO) + """
 <p class="note">Antigüedad: +10 % de 5 a 10 años y +25 % a partir de 10 años en limpiezas estándar e intensivas. Desistimiento de 14 días en contratación a distancia. No incluye reparaciones ni eliminación garantizada de manchas permanentes.</p>
 <div class="cta"><a class="btn b-gold" data-area="" href="https://efectomariposaclean-create.github.io/em-operaciones/cliente.html#registro">Crear cuenta y pedir mi bono</a><a class="btn b-ghost" href="presupuesto.html#bono-temporadas-estandar">Calcula tu bono</a><a class="btn b-ghost" data-wa="Hola, me interesa un bono de mantenimiento." href="#" target="_blank" rel="noopener">WhatsApp</a></div>
</div></section>""", ld=(faq_ld(FAQ_BONO),))

# ---------------- TARJETA REGALO ----------------
page("tarjeta-regalo.html","Tarjeta regalo para autocaravanas y campers | Efecto Mariposa Clean",
 "Regala una limpieza profesional de autocaravana, camper o caravana en Madrid: tarjetas Esencial, Completa y Premium o importe libre. Digital por correo o impresa en caja regalo.",
 head("Tarjeta regalo","Regala el cuidado de su hogar sobre ruedas","El regalo perfecto para quien tiene autocaravana, camper o caravana: una limpieza profesional para que su próximo viaje empiece como se merece.","Tarjeta regalo") + """
<section class="band"><div class="wrap"><p class="kick">Diséñala</p><h2>Crea tu tarjeta</h2>
<div class="giftgrid">
 <form class="panel" id="gift" novalidate>
  <fieldset><legend>Elige tu tarjeta</legend><div class="row2">
   <label class="opt"><input type="radio" name="gt" value="esencial" checked><span>Esencial · 200 €<em>Limpieza interior</em></span></label>
   <label class="opt"><input type="radio" name="gt" value="completa"><span>Completa · 250 €<em>Interior + exterior</em></span></label>
   <label class="opt"><input type="radio" name="gt" value="premium"><span>Premium · 300 €<em>Interior + exterior + un extra</em></span></label>
   <label class="opt"><input type="radio" name="gt" value="libre"><span>Importe libre<em>Solo en digital</em></span></label></div>
   <div class="hide" id="libreRow" style="margin-top:12px"><label class="f" for="gimp">Importe</label><select id="gimp" name="gimp"><option>50</option><option selected>100</option><option>150</option><option>250</option><option>500</option></select></div></fieldset>
  <fieldset><legend>Formato</legend><div class="row2">
   <label class="opt"><input type="radio" name="gfmt" value="digital" checked><span>Digital<em>Por correo, lista para regalar</em></span></label>
   <label class="opt"><input type="radio" name="gfmt" value="impresa" id="gfmtImp"><span>Impresa<em>En caja regalo</em></span></label></div></fieldset>
  <fieldset><legend>Personalízala</legend><div class="row2">
   <div><label class="f" for="gpara">Para</label><input type="text" id="gpara" placeholder="Ej. Papá"></div>
   <div><label class="f" for="gde">De</label><input type="text" id="gde" placeholder="Ej. Lucía y Pablo"></div></div>
   <label class="f" for="gded" style="margin-top:12px">Dedicatoria</label><textarea id="gded" maxlength="140" placeholder="Para que la próxima ruta empiece como se merece."></textarea></fieldset>
  <fieldset id="gdata"><legend>Tus datos</legend>
   <p class="hint">Te llega un correo con el pago (Bizum o transferencia). En cuanto lo recibimos, te enviamos el código de la tarjeta.</p>
   <div class="row2">
    <div><label class="f" for="gnombre">Nombre y apellidos *</label><input type="text" id="gnombre" required autocomplete="name"></div>
    <div><label class="f" for="gtel">Teléfono *</label><input type="tel" id="gtel" required autocomplete="tel"></div>
    <div><label class="f" for="gemail">Tu correo *</label><input type="email" id="gemail" required autocomplete="email"></div>
    <div><label class="f" for="gemailpara">Correo de quien la recibe (opcional)</label><input type="email" id="gemailpara" placeholder="Si quieres que le llegue a él/ella"></div>
    <div><label class="f" for="gconocio">¿Cómo nos has conocido?</label><select id="gconocio" class="conocio"><option value="">Elige una opción</option>""" + "".join(f"<option>{c}</option>" for c in CON) + """</select><input type="text" id="gcolab" class="hide colab" placeholder="Nombre o código del colaborador" style="margin-top:8px"></div>
   </div>
   <input type="text" id="gtrap" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px">
   <label class="chk" style="margin-top:12px"><input type="checkbox" id="gofer"> Quiero recibir ofertas exclusivas para clientes por correo.</label>
   <label class="chk" style="margin-top:4px"><input type="checkbox" id="gpriv" required> He leído y acepto la <a href="privacidad.html" target="_blank">política de privacidad</a>. *</label>
   <button class="btn b-gold" type="submit" id="gsend" style="width:100%;margin-top:14px">Pedir mi tarjeta regalo</button>
   <p class="fstatus" id="gstatus" role="alert"></p>
   <a class="btn b-ghost" id="gwa" href="#" target="_blank" rel="noopener" style="width:100%;margin-top:6px">Prefiero pedirla por WhatsApp</a>
  </fieldset>
  <div class="sent hide" id="gsent"><h3>¡Pedido recibido!</h3><p>Referencia <b id="gref"></b>. Te hemos enviado un correo con los datos para el pago de <b id="gtot"></b>. En cuanto lo recibamos, te mandamos el código de la tarjeta.</p><p class="note" style="margin:10px 0 0">¿No ves el correo? Mira en «Promociones» o «Spam», o escríbenos por WhatsApp al 614 065 526.</p></div>
 </form>
 <div>
  <div class="gcard" aria-live="polite"><img class="wm" src="img/marca-agua.webp" alt="" aria-hidden="true">
   <div><div class="gt">EFECTO MARIPOSA CLEAN · TARJETA REGALO</div></div>
   <div><div class="gv" id="cv">200 €</div><div class="gn" id="cn"></div></div>
   <div><div class="gline"></div><p style="margin:10px 0 2px;font-weight:700" id="cpara"></p><p class="gm" id="cmsg" style="margin:0"></p><p class="gm" id="cde" style="margin:4px 0 0"></p></div>
  </div>
  <ul class="ticks" style="margin-top:28px"><li>Quien la recibe tiene un código (tipo VR2026001) y lo escribe al pedir su presupuesto o lo guarda en su área de clientes</li><li>Saldo con IVA incluido, válido 12 meses desde que se emite</li><li>Para uno o varios servicios</li><li>Si su vehículo es más grande, solo paga la diferencia</li><li>Servicio en la Comunidad de Madrid</li></ul>
  <p class="warn" style="margin-top:18px">Navidad: impresa, pídela antes del 18 de diciembre. Digital, hasta el mismo día 24 (y para Reyes, hasta el 5 de enero).</p>
 </div>
</div></div></section>
<section class="band alt"><div class="wrap"><p class="kick">Cómo funciona</p><h2>Tres pasos</h2>
 <ol class="proc"><li><h3>Nos la pides</h3><p>Eliges tarjeta, formato y dedicatoria, y nos la envías. Pagas por Bizum o transferencia.</p></li><li><h3>La recibes</h3><p>En cuanto confirmamos el pago, creamos su código. Digital, por correo; impresa, en caja regalo.</p></li><li><h3>La disfruta</h3><p>Quien la recibe pide su presupuesto en la web o en su área de clientes, escribe su código y se le descuenta del total.</p></li></ol></div></section>""")

# ---------------- SEO: AUTOCARAVANAS / CAMPER / OZONO ----------------
def seo_page(fn, title, desc, kick, h1, lead, crumbs, img, intro_h, intro, faqs, hashv):
    page(fn, title, desc, head(kick,h1,lead,crumbs) + f"""
<section class="band"><div class="wrap split">
 <div><p class="kick">{kick}</p><h2>{intro_h}</h2><div class="orn">✦</div>{intro}
  <div class="cta"><a class="btn b-gold" href="presupuesto.html#{hashv}">Calcular mi precio</a><a class="btn b-ghost" data-wa="Hola, quería presupuesto para limpiar mi vehículo." href="#" target="_blank" rel="noopener">WhatsApp</a></div></div>
 <figure class="rv"><img src="img/{img}" alt="{h1}" loading="lazy" style="object-fit:contain;background:#fbf8f1"></figure></div></section>
<section class="band alt"><div class="wrap"><p class="kick">Niveles</p><h2>Elige la limpieza</h2>{LEVELS}</div></section>
<section class="band"><div class="wrap"><p class="kick">Cómo trabajamos</p><h2>Así lo hacemos</h2>{PROCESS}</div></section>
<section class="band alt"><div class="wrap split" style="align-items:start">
 <div><p class="kick">Dónde</p><h2>Municipios donde trabajamos</h2><ul class="towns">{"".join(f"<li>{t}</li>" for t in TOWNS)}</ul></div>
 <div><p class="kick">Preguntas</p><h2>Dudas frecuentes</h2>{faq_html(faqs)}</div></div></section>""", ld=(faq_ld(faqs),))

seo_page("limpieza-autocaravanas-madrid.html","Limpieza de autocaravanas en Madrid | Efecto Mariposa Clean",
 "Limpieza profesional de autocaravanas perfiladas, capuchinas e integrales en Madrid. Interior, exterior, tapicerías y ozono. Interior desde 189 € con IVA.",
 "Autocaravanas · Madrid","Limpieza de autocaravanas en Madrid","Perfiladas, capuchinas e integrales: limpieza interior y exterior a domicilio o con cita en la Comunidad de Madrid.","Autocaravanas en Madrid",
 "v-autocaravana.webp","Tu autocaravana, como el primer día",
 "<p class='lead'>Una autocaravana es mucho más que un vehículo: es tu casa en ruta. Por eso la limpiamos como si fuera nuestra, de la cabina a la cama, pasando por la cocina, el baño y cada hueco.</p><p class='lead'>Interior estándar desde 269 € en perfilada, 289 € en capuchina y 309 € en integral. Intensivo, con tapicerías y ozono incluidos, desde 449 €.</p>",
 [("¿Cuánto cuesta limpiar una autocaravana en Madrid?","Interior estándar: perfilada 269 €, capuchina 289 €, integral 309 €, IVA incluido. Con exterior básico: 358 €, 388 € y 418 €."),
  ("¿Limpiáis la capuchina y la cama de la cabina?","Sí, entra en la limpieza interior. Los colchones por extracción son un extra: 69 € individual y 99 € doble."),
  ("¿Cada cuánto conviene limpiarla?","Al menos antes y después de la temporada. Si la usas a menudo, el bono Temporadas (4 al año) es el más elegido.")],"v-perf")
seo_page("limpieza-camper-madrid.html","Limpieza de campers y furgonetas camperizadas en Madrid | Efecto Mariposa Clean",
 "Limpieza profesional de campers y furgonetas camperizadas en Madrid. Mini, mediana o gran camper. Interior desde 149 € con IVA, exterior y ozono.",
 "Campers · Madrid","Limpieza de campers en Madrid","Mini, mediana o gran camper: la dejamos lista para la próxima escapada, por dentro y por fuera.","Campers en Madrid",
 "v-camper.webp","Tu camper, lista para la próxima escapada",
 "<p class='lead'>En una camper cada centímetro cuenta, y la suciedad se nota enseguida: arena, pelos, olor a cerrado. Limpiamos cabina, vivienda, cocina, nevera y cristales con productos profesionales.</p><p class='lead'>Interior estándar: mini camper 199 €, camper mediana 219 €, gran camper 249 €. Mantenimiento desde 149 €.</p>",
 [("¿Cuánto cuesta limpiar una camper?","Interior estándar desde 199 € (mini camper), IVA incluido. Con exterior básico, desde 248 €."),
  ("¿Quitáis el olor a perro?","La limpieza intensiva incluye tapicerías y ozono, que elimina la mayoría de olores persistentes. En la estándar puedes añadir el ozono por 49 €."),
  ("¿Podéis venir a mi garaje?","Sí, a domicilio dentro de la Comunidad de Madrid con un suplemento del 10 %.")],"v-cmed")
seo_page("tratamiento-ozono.html","Tratamiento de ozono para autocaravanas y campers | Efecto Mariposa Clean",
 "Desinfección con ozono para autocaravanas, campers y caravanas en Madrid: elimina olores, bacterias y hongos. 49 € como extra; incluido en la limpieza intensiva.",
 "Ozono","Tratamiento de ozono para autocaravanas","Desinfección del habitáculo que elimina olores persistentes, bacterias y hongos. 49 € como extra, o incluido en la limpieza intensiva.","Ozono",
 "ozono.webp","Adiós al olor a cerrado",
 "<p class='lead'>El ozono llega donde no llega el trapo: tapicerías, cortinas, conductos y rincones. Es ideal tras el invierno, si viajan mascotas o si notas humedad.</p><p class='lead'>Se aplica con el vehículo cerrado y, tras ventilarlo, queda listo para usar. Lo combinamos con la limpieza estándar o intensiva.</p>",
 [("¿Cuánto cuesta el ozono?","49 € como extra de la limpieza estándar, IVA incluido. En la intensiva ya va incluido."),
  ("¿Quita el olor a mascota?","Ayuda mucho; para mejores resultados lo combinamos con la limpieza intensiva con extracción de tapicerías."),
  ("¿Es seguro?","Sí, se aplica con el vehículo vacío y cerrado y se ventila antes de entregarlo.")],"suelta-est-ozono")

# ---------------- SOBRE NOSOTROS ----------------
page("sobre-nosotros.html","Sobre nosotros | Efecto Mariposa Clean",
 "Quiénes somos: limpieza profesional de autocaravanas y campers en la Comunidad de Madrid, con atención personal, productos profesionales y resultados cuidados.",
 head("Sobre nosotros","Cuidamos tu hogar sobre ruedas","Nacimos para ofrecer limpieza y detailing profesional a autocaravanas, campers y caravanas, allí donde están.","Nosotros") + """
<section class="band"><div class="wrap split">
 <div><p class="kick">Nuestra historia</p><h2>Más que un vehículo</h2><div class="orn">✦</div>
  <p class="lead">Una autocaravana no es solo transporte: es donde viajas, descansas y vives tus mejores momentos. Efecto Mariposa Clean nace para cuidarla con el detalle que merece, con productos de calidad, trato cercano y servicio en toda la Comunidad de Madrid.</p>
  <p class="lead">Nuestra filosofía es sencilla: trabajo bien hecho, transparencia y atención personal. Escuchamos qué necesitas, te proponemos una solución a medida y tratamos cada vehículo como si fuera nuestro.</p></div>
 <figure class="rv"><img src="img/interior.webp" alt="Interior de autocaravana limpio" loading="lazy"></figure></div></section>
<section class="band alt"><div class="wrap"><p class="kick">Por qué elegirnos</p><h2>Lo que nos diferencia</h2>
 <div class="grid">
  <article class="card rv"><div class="in"><h3>Vamos donde estés</h3><p>A domicilio en la Comunidad de Madrid, sin que tengas que mover el vehículo.</p></div></article>
  <article class="card rv"><div class="in"><h3>Atención personal</h3><p>Adaptamos cada servicio a lo que tu vehículo necesita de verdad.</p></div></article>
  <article class="card rv"><div class="in"><h3>Productos profesionales</h3><p>Productos específicos y equipos profesionales para resultados seguros y duraderos.</p></div></article>
  <article class="card rv"><div class="in"><h3>Precios claros</h3><p>Tarifas cerradas con IVA y presupuesto al momento, sin sorpresas.</p></div></article>
 </div></div></section>
<section class="band" id="empresas"><div class="wrap split rev">
 <div><p class="kick">Empresas y flotas</p><h2>Alquiler, venta y flotas</h2><div class="orn">✦</div>
  <p class="lead">Trabajamos con empresas de alquiler y venta de autocaravanas, campers y caravanas, y con flotas de furgonetas y vehículos industriales. Servicios puntuales o planificación recurrente, con condiciones profesionales.</p>
  <div class="cta"><a class="btn b-navy" data-wa="Hola, escribo de una empresa y nos interesan vuestras condiciones para flotas." href="#" target="_blank" rel="noopener">Pedir condiciones para empresas</a></div></div>
 <figure class="rv"><img src="img/v-furgoneta.webp" alt="Furgoneta de flota tras la limpieza" loading="lazy"></figure></div></section>
<section class="band alt"><div class="wrap"><p class="kick">Cómo trabajamos</p><h2>Paso a paso</h2>""" + PROCESS + "</div></section>")

# ---------------- FLOTAS ----------------
FTYPES=["Furgonetas","Vehículos industriales","Cabezas tractoras / camiones","Autobuses y microbuses","Autocaravanas de alquiler","Coches de empresa"]
FLEET_FORM = """<form class="panel" id="fleet" novalidate>
 <h3>Pide una propuesta para tu flota</h3><p class="hint">Te llamamos para conocer vuestra flota y os preparamos una propuesta a medida.</p>
 <div class="row2">
  <div><label class="f" for="fcomp">Empresa *</label><input type="text" id="fcomp" required autocomplete="organization"></div>
  <div><label class="f" for="fcname">Persona de contacto *</label><input type="text" id="fcname" required autocomplete="name"></div>
  <div><label class="f" for="fphone">Teléfono *</label><input type="tel" id="fphone" required pattern="[+0-9 ()-]{9,30}" autocomplete="tel"></div>
  <div><label class="f" for="femail">Correo *</label><input type="email" id="femail" required autocomplete="email"></div>
  <div><label class="f" for="ftown">¿Dónde están los vehículos? *</label><input type="text" id="ftown" required placeholder="Municipio o polígono"></div>
  <div><label class="f" for="fconocio">¿Cómo nos has conocido?</label><select id="fconocio" class="conocio"><option value="">Elige una opción</option><option>Google</option><option>Instagram</option><option>TikTok</option><option>Facebook</option><option>Recomendación</option><option>Caravaning K2</option><option>Colaborador</option><option>Folleto o QR</option><option>Ya soy cliente</option><option>Otros</option></select><input type="text" id="fcolab" class="hide colab" placeholder="Nombre o código del colaborador" style="margin-top:8px"></div>
  <div><label class="f" for="fcount">Número de vehículos</label><select id="fcount"><option>1–5</option><option>6–15</option><option>16–40</option><option>Más de 40</option></select></div>
 </div>
 <p class="f" style="margin:16px 0 6px;font-weight:700;font-size:14px">Tipo de vehículos *</p>
 <div class="chips">""" + "".join(f'<label class="opt"><input type="checkbox" name="ftype" value="{t}"><span>{t}</span></label>' for t in FTYPES) + """</div>
 <label class="f" for="ffreq" style="margin-top:14px">Frecuencia que buscáis</label><select id="ffreq"><option>Puntual</option><option>Semanal</option><option>Quincenal</option><option>Mensual</option><option>Según rotación / entregas</option><option>Por definir</option></select>
 <label class="f" for="fnotes" style="margin-top:14px">Cuéntanos más</label><textarea id="fnotes" maxlength="1500" placeholder="Qué limpiar, horarios, si hay agua y luz en vuestras instalaciones…"></textarea>
 <input type="text" id="ftrap" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px">
 <label class="chk" style="margin-top:12px"><input type="checkbox" id="fofer"> Quiero recibir ofertas exclusivas por correo.</label>
   <label class="chk" style="margin-top:4px"><input type="checkbox" id="fpriv" required> He leído y acepto la <a href="privacidad.html" target="_blank">política de privacidad</a>. *</label>
 <button class="btn b-gold" type="submit" id="fsend" style="width:100%;margin-top:14px">Solicitar propuesta</button>
 <p class="fstatus" id="ffstatus" role="alert"></p>
</form>
<div class="sent hide" id="fsent"><h3>¡Solicitud recibida!</h3><p>Te llamaremos en breve para conocer vuestra flota y preparar la propuesta.</p></div>"""

FAQ_FLOTA=[("¿Tenéis tarifas cerradas para flotas?","Cada flota es distinta: preparamos una propuesta según número y tipo de vehículos, frecuencia y ubicación."),
 ("¿Limpiáis en nuestras instalaciones?","Sí, vamos a vuestra base, nave o campa en la Comunidad de Madrid y nos adaptamos a vuestros horarios y rotaciones."),
 ("¿Qué recibimos después de cada limpieza?","Un registro de cada vehículo con fotos e incidencias detectadas, para que tengáis todo controlado."),
 ("¿Hacéis reparaciones o pulidos?","No. Nos dedicamos a la limpieza profunda: sin reparaciones, chapa, pintura ni pulidos.")]
page("flotas.html","Limpieza de flotas de empresa en Madrid | Efecto Mariposa Clean",
 "Limpieza profesional de flotas en Madrid: furgonetas, vehículos industriales, cabezas tractoras, autobuses y autocaravanas de alquiler. En vuestras instalaciones y con planificación.",
 head("Flotas y empresas","Limpieza de flotas en Madrid","Furgonetas, vehículos industriales, cabezas tractoras, autobuses y flotas de alquiler de autocaravanas. Vamos a vuestras instalaciones y planificamos con vosotros.","Flotas") + f"""
<section class="band"><div class="wrap split">
 <div class="rv"><p class="kick">Para empresas</p><h2>Vuestros vehículos, siempre presentables</h2><div class="orn">✦</div>
  <p class="lead">Un vehículo limpio es la primera imagen de vuestra empresa y un lugar de trabajo más sano para quien lo conduce. Nos ocupamos de la limpieza para que vuestro equipo se centre en lo suyo.</p>
  <p class="lead">Trabajamos con empresas de alquiler y venta de autocaravanas, flotas de reparto, transporte y servicios.</p>
  <div class="cta"><a class="btn b-gold" href="#propuesta">Pedir propuesta</a><a class="btn b-ghost" data-wa="Hola, escribo de una empresa y nos interesa la limpieza de nuestra flota." href="#" target="_blank" rel="noopener">WhatsApp</a></div></div>
 <figure class="rv"><img src="img/v-furgoneta.webp" alt="Furgoneta de flota de empresa" loading="lazy" style="object-fit:contain;background:#fbf8f1"></figure></div></section>
<section class="band alt"><div class="wrap"><p class="kick">Vehículos</p><h2>Qué flotas limpiamos</h2>
 <div class="grid">
  <article class="card rv"><div class="in"><h3>Furgonetas y vehículos industriales</h3><p>Cabina completa: salpicadero, asientos, alfombrillas, puertas y cristales. Zona de carga bajo valoración.</p></div></article>
  <article class="card rv"><div class="in"><h3>Cabezas tractoras y camiones</h3><p>Cabina y litera, el espacio donde vuestros conductores trabajan y descansan. <a href="cabezas-tractoras.html">Ver más</a></p></div></article>
  <article class="card rv"><div class="in"><h3>Autobuses y microbuses</h3><p>Puesto de conductor, asientos, pasillo y cristales interiores.</p></div></article>
  <article class="card rv"><div class="in"><h3>Alquiler de autocaravanas</h3><p>Limpieza entre alquileres para entregar cada vehículo impecable al siguiente cliente.</p></div></article>
 </div></div></section>
<section class="band"><div class="wrap"><p class="kick">Cómo trabajamos con flotas</p><h2>Un servicio que se adapta a vuestra operativa</h2>
 <ol class="proc">
  <li><h3>Visita y estudio</h3><p>Conocemos vuestra flota, instalaciones, horarios y nivel de uso.</p></li>
  <li><h3>Propuesta a medida</h3><p>Tarifa según volumen y frecuencia, sin compromisos innecesarios.</p></li>
  <li><h3>En vuestro puesto de trabajo</h3><p>Limpiamos en vuestra base o campa, coordinados con rotaciones y entregas.</p></li>
  <li><h3>Registro de cada limpieza</h3><p>Fotos e incidencias de cada vehículo para que lo tengáis todo controlado.</p></li>
 </ol></div></section>
<section class="band alt" id="propuesta"><div class="wrap split" style="align-items:start">
 <div><p class="kick">Propuesta</p><h2>Hablemos de vuestra flota</h2><p class="lead">Rellena el formulario y te llamamos. Para flotas no hay calculadora: cada empresa tiene su volumen y su forma de trabajar.</p>
  <h3 style="margin-top:24px">Preguntas frecuentes</h3>{faq_html(FAQ_FLOTA)}</div>
 <div>{FLEET_FORM}</div></div></section>""", ld=(faq_ld(FAQ_FLOTA),))

FAQ_CAB=[("¿Limpiáis la litera?","Sí: cabina, litera, salpicadero, asientos, alfombrillas y cristales interiores."),
 ("¿Venís a la campa?","Sí, a vuestra base o campa en la Comunidad de Madrid, coordinados con los turnos."),
 ("¿Cuánto cuesta?","Depende del estado y del número de cabezas. Para flotas preparamos una propuesta a medida.")]
page("cabezas-tractoras.html","Limpieza de cabezas tractoras y camiones en Madrid | Efecto Mariposa Clean",
 "Limpieza profunda de cabinas de cabezas tractoras y camiones en Madrid: cabina, litera, asientos y desinfección con ozono. En vuestra campa o base.",
 head("Cabezas tractoras","Limpieza de cabezas tractoras y camiones","La cabina es la casa y la oficina del conductor. La dejamos limpia, desinfectada y sin olores, en vuestra campa o base.","<a href='flotas.html'>Flotas</a> › Cabezas tractoras") + f"""
<section class="band"><div class="wrap split" style="align-items:start">
 <div class="rv"><p class="kick">Qué incluye</p><h2>Cabina y litera, a fondo</h2><div class="orn">✦</div>
  <ul class="ticks"><li>Aspirado y limpieza de cabina y litera</li><li>Salpicadero, mandos, puertas y cristales interiores</li><li>Asientos y tapicerías por extracción</li><li>Desinfección con ozono contra olores</li><li>Exterior como complemento</li></ul>
  <p class="note" style="margin-top:14px">Sin reparaciones, chapa, pintura ni pulidos.</p></div>
 <div>{FLEET_FORM}</div></div></section>
<section class="band alt"><div class="wrap"><p class="kick">Preguntas</p><h2>Dudas frecuentes</h2>{faq_html(FAQ_CAB)}</div></section>""", ld=(faq_ld(FAQ_CAB),))

# ---------------- PRIVACIDAD ----------------
page("privacidad.html","Política de privacidad | Efecto Mariposa Clean","Cómo tratamos los datos que nos facilitas en los formularios de Efecto Mariposa Clean.",
 head("Legal","Política de privacidad","Cómo tratamos los datos que nos facilitas a través de esta web.","Privacidad") + f"""
<section class="band"><div class="wrap" style="max-width:820px">
 <h3>Responsable</h3><p>Efecto Mariposa Clean · Comunidad de Madrid · {MAIL} · {WA_TXT}.</p>
 <h3>Qué datos recogemos</h3><p>Los que nos das en los formularios: nombre y apellidos, teléfono, correo electrónico (opcional), ubicación aproximada del vehículo, datos del vehículo y del servicio que te interesa, y los comentarios que quieras añadir.</p>
 <h3>Para qué</h3><p>Para preparar y enviarte el presupuesto que solicitas, contactarte por el medio que elijas y, si nos contratas, prestar el servicio. No enviamos publicidad sin tu consentimiento.</p>
 <h3>Base legal</h3><p>Tu consentimiento y la aplicación de medidas precontractuales a petición tuya.</p>
 <h3>Conservación</h3><p>Mientras sea necesario para atender tu solicitud y, si hay contratación, durante los plazos legales.</p>
 <h3>Destinatarios</h3><p>No cedemos tus datos a terceros salvo obligación legal. Los datos se guardan en servicios de Google (Google Workspace) usados por Efecto Mariposa Clean.</p>
 <h3>Tus derechos</h3><p>Puedes acceder, rectificar, suprimir, oponerte, limitar el tratamiento o pedir la portabilidad escribiendo a {MAIL}. Si crees que no hemos atendido bien tu solicitud, puedes reclamar ante la Agencia Española de Protección de Datos (aepd.es).</p>
</div></section>""")

# ---------------- COCHES ----------------
CAR_SVG = {
 "p":'<svg viewBox="0 0 120 50" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"><path d="M14 36V28l10-3 12-11h30l14 11 14 3v8z"/><path d="M40 16h12v10H30zM56 16h10l10 10H56z"/><circle cx="34" cy="37" r="6" fill="var(--card)"/><circle cx="84" cy="37" r="6" fill="var(--card)"/></svg>',
 "m":'<svg viewBox="0 0 120 50" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"><path d="M8 36V27l12-3 14-11h38l16 11 16 4v8z"/><path d="M38 15h14v10H28zM56 15h14l12 10H56z"/><circle cx="30" cy="37" r="6" fill="var(--card)"/><circle cx="90" cy="37" r="6" fill="var(--card)"/></svg>',
 "g":'<svg viewBox="0 0 120 50" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"><path d="M6 37V22l8-2 10-11h58l12 11 18 3v14z"/><path d="M28 12h22v10H20zM54 12h24l10 10H54z"/><circle cx="30" cy="38" r="7" fill="var(--card)"/><circle cx="90" cy="38" r="7" fill="var(--card)"/></svg>'}
FAQ_CAR=[("¿Cuánto cuesta limpiar el coche por dentro?","El interior básico va de 42,35 € (pequeño) a 66,55 € (grande o SUV), IVA incluido."),
 ("¿Qué diferencia hay entre básico e intensivo?","El básico es aspirado, polvo, superficies y cristales. El intensivo añade más detalle y suciedad habitual adherida. La extracción de tapicerías es un extra."),
 ("¿Pulís o hacéis tratamientos cerámicos?","No. Hacemos limpieza: sin pulidos, cerámicos, restauración ni reparaciones."),
 ("¿Venís a casa?","Sí, en la Comunidad de Madrid. Si estás lejos de nuestra zona habitual, valoramos el desplazamiento antes.")]
page("limpieza-coches.html","Limpieza de coches y SUV a domicilio en Madrid | Efecto Mariposa Clean",
 "Limpieza interior y exterior de coches, turismos y SUV en Madrid: básica o intensiva, tapicerías, maletero y pelos de mascota. Calcula tu precio con IVA al momento.",
 head("Coches y SUV","Limpieza de coches y SUV","Interior, exterior, tapicerías y pelos de mascota. Calcula el precio de tu coche al momento.","Coches") + f"""
<section class="band"><div class="wrap split">
 <div class="rv"><p class="kick">Precio al momento</p><h2>Calcula el precio de tu coche</h2><div class="orn">✦</div>
  <div class="scroll"><table><thead><tr><th>Servicio</th><th>Pequeño</th><th>Mediano</th><th>Grande / SUV</th></tr></thead><tbody>
   <tr><td>Interior básico</td><td>42,35 €</td><td>54,45 €</td><td>66,55 €</td></tr><tr><td>Interior + exterior básico</td><td>72,60 €</td><td>90,75 €</td><td>108,90 €</td></tr>
   <tr><td>Interior intensivo</td><td>90,75 €</td><td>108,90 €</td><td>133,10 €</td></tr><tr><td>Intensivo + exterior básico</td><td>121,00 €</td><td>145,20 €</td><td>175,45 €</td></tr></tbody></table></div>
  <p class="note" style="margin-top:10px">IVA incluido. Extras: asiento textil 24,20 €, tapicería completa 96,80 €, maletero profundo 24,20 €, eliminación de pelos 30,25 €. A domicilio sin recargo.</p>
  <div class="cta"><a class="btn b-gold" href="presupuesto.html#coche">Calcular mi presupuesto</a><a class="btn b-ghost" href="bonos.html">Bonos de coche</a></div></div>
 <figure class="rv"><img src="img/exterior.webp" alt="Lavado exterior a mano" loading="lazy"></figure></div></section>
<section class="band alt"><div class="wrap split" style="align-items:start">
 <div><p class="kick">Qué incluye</p><h2>Básico o intensivo</h2><div class="orn">✦</div>
  <ul class="ticks"><li><b>Interior básico:</b> aspirado, polvo, superficies y cristales</li><li><b>Exterior básico:</b> prelavado, lavado a mano, llantas accesibles, aclarado y secado</li><li><b>Intensivo:</b> más detalle y suciedad habitual adherida</li><li class="no">Sin pulidos, cerámicos ni restauración</li></ul></div>
 <div><p class="kick">Preguntas</p><h2>Dudas frecuentes</h2>{faq_html(FAQ_CAR)}</div></div></section>""", ld=(faq_ld(FAQ_CAR),))

# ---------------- Propuesta de diseño v2 (vista previa, sin indexar) ----------------
exec(open("parts/v2.py").read())
BUT = '<div class="x-butter" style="{p}"><svg viewBox="0 0 40 40"><g fill="#e7cf91"><path class="w" d="M20 20 C8 4 0 12 6 20 C0 28 8 34 20 22z"/><path class="w w2" d="M20 20 C32 4 40 12 34 20 C40 28 32 34 20 22z" fill="#fff3d1"/></g><rect x="19" y="13" width="2" height="16" rx="1" fill="#18264f"/></svg></div>'
APPS = [("Seguimiento en directo","Mira en qué fase está tu vehículo"),("Fotos de tu limpieza","Antes y después, en tu móvil"),("Albarán con firma","Lo confirmas con el dedo"),("Monedero","Bonos, tarjetas regalo y descuentos"),("Habla con nosotros","Cambios y dudas, sin llamadas")]
XT, XS = explore_multi()
tabs = "".join(f'<button type="button" class="x-tab" data-s="{i}"><b>{t}</b><span>{d}</span><i class="bar"></i></button>' for i,(t,d) in enumerate(APPS))
page("prueba-diseno.html","Propuesta de diseño | Efecto Mariposa Clean","Vista previa del nuevo diseño interactivo de Efecto Mariposa Clean.",
f"""<link rel="stylesheet" href="css/v2.css?v=1">
<section class="x-hero"><canvas class="x-bubbles" aria-hidden="true"></canvas>{BUT.format(p="left:8%;top:18%")}{BUT.format(p="left:58%;top:70%;animation-delay:-4s;width:26px;height:26px")}
<div class="wrap">
 <div><p class="kick">Limpieza profesional · Comunidad de Madrid</p>
  <h1>Tu autocaravana, <em>como el primer día</em></h1>
  <p class="lead">Limpiamos autocaravanas, campers y caravanas por dentro y por fuera, en tu casa o en nuestra base. Y lo sigues todo desde tu móvil.</p>
  <div class="x-chips"><span class="x-chip">✦ Interior y exterior</span><span class="x-chip">✦ Tapicerías y ozono</span><span class="x-chip">✦ A domicilio</span><span class="x-chip">✦ Precio al momento</span></div>
  <div class="cta"><a class="btn b-gold" href="presupuesto.html">Calcular mi precio</a><a class="btn b-ghost" href="#explora">Ver qué limpiamos</a></div></div>
 <div class="x-scene">
  <div class="x-layer" data-d="5"><div class="x-grid"></div></div>
  <div class="x-layer" data-d="9"><div class="x-glow"></div></div>
  <div class="x-layer" data-d="16">{HERO_SVG}</div>
  <div class="x-layer" data-d="30"><span class="x-hud" style="left:6%;top:6%">Interior · <b>impecable</b></span><span class="x-hud" style="right:2%;top:22%">Olores · <b>0</b></span><span class="x-hud" style="left:38%;bottom:2%">Exterior · <b>brillo</b></span></div>
 </div>
</div></section>

<section class="band" id="explora"><div class="wrap">
 <div style="text-align:center;max-width:720px;margin:0 auto 22px"><p class="kick">Explora tu vehículo</p><h2>Elige tu vehículo y toca cada zona</h2><div class="orn">✦</div></div>
 <div class="x-vtabs" role="tablist">{XT}</div>
 <div class="x-explore"><div><div class="x-van"><div class="x-stage">{XS}</div><span class="x-floor"></span></div><div class="x-dots" id="xdots"></div></div><div class="x-panel" id="xpanel" aria-live="polite"></div></div>
</div></section>

<section class="band alt"><div class="wrap">
 <div style="text-align:center;margin-bottom:24px"><p class="kick">Servicios</p><h2>Cada detalle, a fondo</h2></div>
 <div class="x-cards">
  <a class="x-c3" href="servicios.html"><div class="bg" style="background-image:url(img/interior.webp)"></div><span class="tag">Interior</span><div class="in"><b>Limpieza interior</b><span>Salón, cocina, baño y dormitorio</span></div><i class="shine"></i></a>
  <a class="x-c3" href="servicios.html"><div class="bg" style="background-image:url(img/exterior.webp)"></div><span class="tag">Exterior</span><div class="in"><b>Lavado exterior</b><span>Carrocería, techo y llantas</span></div><i class="shine"></i></a>
  <a class="x-c3" href="servicios.html"><div class="bg" style="background-image:url(img/tapiceria.webp)"></div><span class="tag">Tapicerías</span><div class="in"><b>Tapicerías</b><span>Sofás, cojines y asientos</span></div><i class="shine"></i></a>
  <a class="x-c3" href="servicios.html"><div class="bg" style="background-image:url(img/ozono.webp)"></div><span class="tag">Ozono</span><div class="in"><b>Tratamiento de ozono</b><span>Fuera olores y bacterias</span></div><i class="shine"></i></a>
 </div>
</div></section>

<section class="band alt" id="pasos"><div class="wrap">
 <div style="text-align:center;max-width:720px;margin:0 auto 26px"><p class="kick">Tu presupuesto</p><h2>Tu precio en 4 pasos, en 1 minuto</h2><div class="orn">✦</div></div>
 <div class="x-steps4">
  <ol class="x-sl">
   <li data-k="0"><b>Elige tu vehículo</b><span>Autocaravana, camper, caravana, coche…</span><i class="bar"></i></li>
   <li data-k="1"><b>Elige la limpieza</b><span>Mantenimiento, estándar o intensiva</span><i class="bar"></i></li>
   <li data-k="2"><b>Extras y lugar</b><span>Ozono, tapicerías, a domicilio o en nuestra base</span><i class="bar"></i></li>
   <li data-k="3"><b>Precio al momento</b><span>Lo envías y te llega a tu correo y a tu área</span><i class="bar"></i></li>
  </ol>
  <div class="x-sv">
   <div class="x-sp" data-k="0"><div class="x-vg"><figure><img src="img/v-autocaravana.webp" alt=""><figcaption>Autocaravana</figcaption></figure><figure><img src="img/v-camper.webp" alt=""><figcaption>Camper</figcaption></figure><figure><img src="img/v-caravana.webp" alt=""><figcaption>Caravana</figcaption></figure><figure><img src="img/v-furgoneta.webp" alt=""><figcaption>Furgoneta</figcaption></figure></div></div>
   <div class="x-sp" data-k="1"><div class="x-lv3"><div><small>Para mantener</small><b>Manteni&shy;miento</b></div><div class="hot"><em>La más pedida</em><small>Completa</small><b>Estándar</b></div><div><small>A fondo</small><b>Intensiva</b></div></div></div>
   <div class="x-sp" data-k="2"><div class="x-chipz"><span>+ Ozono</span><span>+ Tapicerías</span><span>+ Exterior básico</span><span>+ Frigorífico muy sucio</span></div><div class="x-place"><span>🏠 A domicilio</span><span>📍 Base San Martín de la Vega</span><span>🏟️ Recinto de Alcalá</span></div></div>
   <div class="x-sp" data-k="3"><div class="x-price"><small>Total con IVA</small><b><span class="x-count" data-to="249">0</span> €</b><p>Con cuenta: −10 % en tu primera limpieza</p><div class="x-sent">✓ Solicitud enviada · te llega al correo</div><p class="x-ej">Precio de ejemplo</p></div></div>
  </div>
 </div>
 <div class="cta" style="justify-content:center;margin-top:22px"><a class="btn b-gold" href="presupuesto.html">Calcular mi precio ahora</a></div>
</div></section>

<section class="band"><div class="wrap x-scan">
 <div class="x-scanimg"><img src="img/interior.webp" alt="Interior de autocaravana limpio" loading="lazy"><i class="x-beam"></i><i class="x-corner a"></i><i class="x-corner b"></i><i class="x-corner c"></i><i class="x-corner d"></i></div>
 <div><p class="kick">Nuestro método</p><h2>Revisamos cada rincón, por orden</h2><div class="orn">✦</div>
  <ul class="x-check"><li><i></i>Revisión inicial y fotos del estado</li><li><i></i>Aspirado de arriba abajo</li><li><i></i>Cocina y baño desengrasados y desinfectados</li><li><i></i>Superficies, cristales y suelos</li><li><i></i>Tapicerías y ozono si lo eliges</li><li><i></i>Revisión final y fotos en tu área de cliente</li></ul>
  <p class="tiny" style="margin:0 0 6px;color:var(--soft)">Nivel de limpieza</p><div class="x-meter"><b></b></div></div>
</div></section>

<section class="band x-app"><div class="wrap">
 <div style="text-align:center;max-width:720px;margin:0 auto 30px"><p class="kick">Área de clientes</p><h2>Tu limpieza, en tu móvil</h2><p>Sin llamadas ni papeles: lo ves todo, lo confirmas todo y lo guardas todo en un solo sitio.</p></div>
 <div class="x-app-grid">
  <div class="x-tabs">{tabs}</div>
  <div style="perspective:1200px"><div class="x-phone"><div class="x-screen">
   <div class="x-sc" data-s="0"><h4>Hola, Ana 👋</h4><div class="mut">Tu área de cliente</div>
    <div class="x-card"><div style="display:flex;justify-content:space-between;align-items:center"><b>Autocaravana · 1234 ABC</b><span class="x-pill g">En limpieza</span></div>
     <div class="x-steps"><i class="d"></i><i class="d"></i><i class="c"></i><i></i></div><div class="x-lbl"><span>Recibida</span><span>Interior</span><span>Exterior</span><span>Lista</span></div>
     <div class="mut" style="margin-top:8px">Te avisamos en cuanto esté lista.</div></div>
    <div class="x-card"><div class="mut">Próxima cita</div><b>Jueves 12 · 9:00</b><div class="mut">Base de San Martín de la Vega</div></div>
    <span class="x-btn g">Pedir otra limpieza</span></div>
   <div class="x-sc" data-s="1"><h4>Fotos de tu limpieza</h4><div class="mut">Autocaravana · 1234 ABC</div>
    <div class="x-ph"><div style="background-image:url(img/interior.webp)"><span>Salón</span></div><div style="background-image:url(img/tapiceria.webp)"><span>Tapicería</span></div><div style="background-image:url(img/exterior.webp)"><span>Exterior</span></div><div style="background-image:url(img/ozono.webp)"><span>Ozono</span></div></div>
    <div class="mut" style="margin-top:10px">Las fotos se quedan 30 días en tu área.</div></div>
   <div class="x-sc" data-s="2"><h4>Albarán del servicio</h4><div class="mut">Autocaravana · 1234 ABC</div>
    <div class="x-card"><div style="display:flex;justify-content:space-between"><span>Limpieza interior estándar</span><span class="x-pill">Hecho</span></div><div style="display:flex;justify-content:space-between;margin-top:6px"><span>Exterior básico</span><span class="x-pill">Hecho</span></div></div>
    <div class="x-card"><div class="mut">Firma del cliente</div><svg class="x-sig" viewBox="0 0 240 70" style="width:100%;height:70px"><path d="M10,50 C30,10 40,60 60,35 S90,20 100,45 S130,60 140,30 S170,20 180,40 S215,55 230,25" fill="none" stroke="#18264f" stroke-width="3" stroke-linecap="round"/></svg></div>
    <span class="x-btn">Confirmar albarán</span></div>
   <div class="x-sc" data-s="3"><h4>Monedero</h4><div class="mut">Tus bonos, tarjetas y descuentos</div>
    <div class="x-card"><div style="display:flex;justify-content:space-between"><b>Bono Temporadas</b><span class="x-pill g">Activo</span></div><div class="x-visits"><i class="u"></i><i></i><i></i><i></i></div><div class="mut" style="margin-top:6px">Quedan 3 de 4 visitas</div></div>
    <div class="x-card"><div style="display:flex;justify-content:space-between"><b>Tarjeta regalo</b><span class="x-pill">Sin usar</span></div><div class="mut">VR2026001 · 250 €</div></div>
    <div class="x-card"><b>−10 % de bienvenida</b><div class="mut">En tu primer servicio desde 150 €</div></div></div>
   <div class="x-sc" data-s="4"><h4>Mi solicitud</h4><div class="mut">S2026-012 · Efecto Mariposa</div>
    <div class="x-bubble me">¿Podéis venir el jueves por la mañana?</div><div class="x-bubble em">¡Claro! Te lo dejamos el jueves 12 a las 9:00 ✅</div><div class="x-bubble me">Perfecto, ¡gracias! 🙌</div>
    <div class="x-card" style="display:flex;gap:8px;align-items:center"><span class="mut" style="flex:1">Escribe un mensaje…</span><b style="color:var(--gold)">➤</b></div></div>
  </div></div><p class="x-note">Pantallas de ejemplo del área de clientes</p></div>
  <div><h3 style="color:#fff;font-size:26px;margin-top:0">Crea tu cuenta gratis</h3><p>Y llévate un <b style="color:#e7cf91">−10 %</b> en tu primera limpieza desde 150 €.</p>
   <div class="cta"><a class="btn b-gold" data-area href="{AREA}#registro">Crear mi cuenta</a><a class="btn b-ghost" style="color:#fff;border-color:rgba(255,255,255,.4)" data-area href="{AREA}#entrar">Ya tengo cuenta</a></div></div>
 </div>
</div></section>
<script src="js/v2.js?v=1" defer></script>""")
_p = open("prueba-diseno.html").read().replace('<meta name="viewport"', '<meta name="robots" content="noindex,nofollow">\n<meta name="viewport"', 1)
open("prueba-diseno.html","w").write(_p)

print("ok")

# ---------------- COLABORADORES ----------------
FAQ_COL = [
 ("¿Tengo que pagar algo o comprar algo?","No. Es gratis, sin mínimos y sin exclusividad. Puedes dejarlo cuando quieras."),
 ("¿Qué vehículos cuentan?","Todos los que limpiamos: coches y SUV, furgonetas, autocaravanas, campers, caravanas y flotas de empresa."),
 ("¿Cuándo cobro?","Cada mes. La comisión aparece en tu área cuando tu cliente ha pagado su servicio, y al cierre de mes te la liquidamos. Si eres particular, por Bizum o transferencia; si eres empresa o autónomo, con tu factura."),
 ("¿Cuánto tiempo gano por cada cliente?","Durante sus primeros 12 meses con nosotros: si repite, vuelves a ganar."),
 ("¿Cómo sé lo que llevo ganado?","En tu área de colaborador ves tus clientes, tus comisiones, lo que se ha pagado y lo que te falta para el siguiente tramo."),
 ("¿Qué clientes cuentan?","Los clientes nuevos que lleguen con tu enlace, tu QR o tu código. No cuentan quienes ya eran clientes nuestros.")]
page("colaboradores.html","Gana dinero extra recomendando Efecto Mariposa | Programa de colaboradores",
 "Recomienda la limpieza profesional de coches, furgonetas, autocaravanas y campers de Efecto Mariposa y gana hasta un 15 % de lo que facturen tus clientes. Sin inversión. Cobras cada mes.",
 head("Programa de colaboradores","Gana un dinero extra recomendándonos","¿Tienes amigos, familia o clientes que tengan que limpiar su vehículo? Compárteles tu enlace y llévate un porcentaje de todo lo que facturen durante su primer año. Sin invertir nada.","Colaboradores") + f"""
<section class="band"><div class="wrap split">
 <div class="rv"><p class="kick">Para cualquiera</p><h2>Todo el mundo conoce a alguien con un vehículo que limpiar</h2><div class="orn">✦</div>
  <p class="lead">Coches, furgonetas de trabajo, autocaravanas, campers o la flota de una empresa: si nos recomiendas y contratan, tú ganas. Ideal para quien tiene muchos contactos, trabaja de cara al público, lleva un taller, un camping o un grupo de viajeros.</p>
  <div class="cta"><a class="btn b-gold" href="{AREA}#colabora" data-area="">Quiero ser colaborador</a><a class="btn b-ghost" data-wa="Hola, me interesa ser colaborador de Efecto Mariposa. ¿Me contáis cómo funciona?" href="#" target="_blank" rel="noopener">Preguntar por WhatsApp</a></div></div>
 <figure class="rv"><img src="img/banner.webp" alt="Limpieza profesional de vehículos Efecto Mariposa" loading="lazy"></figure></div></section>
<section class="band alt"><div class="wrap"><p class="kick">Cuánto ganas</p><h2>Cuanto más recomiendas, más ganas</h2>
 <p class="lead">Un porcentaje de lo que facturan tus clientes en el año (sin IVA). El tramo sube a medida que creces y vuelve a empezar cada enero.</p>
 <div class="grid">
  <article class="card rv"><div class="in"><h3>Para empezar</h3><div class="price">10 %</div><p>Hasta 2.000 € facturados por tus clientes en el año.</p></div></article>
  <article class="card rec rv"><div class="in"><h3>Creciendo</h3><div class="price">12 %</div><p>Desde 2.000 € en el año.</p></div></article>
  <article class="card rv"><div class="in"><h3>Top</h3><div class="price">15 %</div><p>Desde 5.000 € en el año, y además <b>100 € de premio</b> al conseguirlo.</p></div></article>
 </div>
 <p class="lead" style="margin-top:22px">Ejemplo: si las personas que traes facturan 3.000 € en el año, ganas unos <b>320 €</b>. Traigas a uno o a veinte, lo cobras cada mes.</p></div></section>
<section class="band"><div class="wrap"><p class="kick">Cómo funciona</p><h2>Tres pasos y listo</h2>
 <ol class="proc">
  <li><h3>Te apuntas</h3><p>Creas tu cuenta en el área de clientes y pides ser colaborador. Lo revisamos en 24–48 horas.</p></li>
  <li><h3>Aceptas y compartes</h3><p>Lees y aceptas las condiciones y recibes tu enlace, tu QR y tu código para compartir donde quieras.</p></li>
  <li><h3>Ves cómo crece</h3><p>En tu área ves cada cliente que llega por ti y cada comisión en cuanto pagan su servicio.</p></li>
  <li><h3>Cobras cada mes</h3><p>Te enviamos la liquidación y te lo ingresamos por Bizum o transferencia (o con tu factura si eres empresa).</p></li>
 </ol>
 <div class="cta"><a class="btn b-gold" href="{AREA}#colabora" data-area="">Quiero ser colaborador</a></div></div></section>
<section class="band alt"><div class="wrap split" style="align-items:start">
 <div><p class="kick">Dudas</p><h2>Preguntas frecuentes</h2>{faq_html(FAQ_COL)}</div>
 <div class="panel"><h3 style="margin-top:0">Lo importante</h3><ul style="margin:0;padding-left:18px;line-height:1.7"><li>Sin inversión, sin mínimos y sin exclusividad.</li><li>Ganas durante los primeros 12 meses de cada cliente nuevo.</li><li>Comisión sobre lo facturado sin IVA, cuando el cliente ha pagado.</li><li>Todo queda en tu área: clientes, comisiones y pagos.</li></ul>
  <div class="cta"><a class="btn b-gold" href="{AREA}#colabora" data-area="">Empezar ahora</a></div></div></div></section>""", ld=(faq_ld(FAQ_COL),))
