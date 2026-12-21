# -*- coding: utf-8 -*-
"""Crea guías nuevas a partir de la plantilla de una guía existente (idempotente).
Los precios salen de RATES (js/site.js)."""
import re, json, pathlib, html as H
R = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://www.efectomariposaclean.es/"
js = (R / "js/site.js").read_text(encoding="utf-8")
RATES = json.loads(re.search(r"const RATES=(\[\[.*?\]\]);", js).group(1))
NAMES = json.loads(re.search(r"const NAMES=(\[.*?\]);", js).group(1))
def eur(x): return (f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")).replace(",00", "") + " €"
TPL = (R / "guia-cada-cuanto-limpiar-autocaravana.html").read_text(encoding="utf-8")

rows = "".join(f"<tr><td>{NAMES[i]}</td><td>{eur(r[1])}</td><td>{eur(r[2])}</td><td>{eur(r[1]+r[3])}</td></tr>" for i, r in enumerate(RATES))
lo, hi = lambda c: min(r[c] for r in RATES), lambda c: max(r[c] for r in RATES)

G = [
 dict(slug="guia-precio-limpieza-autocaravana",
  title="¿Cuánto cuesta limpiar una autocaravana en Madrid?",
  desc=f"Precios reales de limpieza de autocaravanas, campers y caravanas en Madrid: interior estándar desde {eur(lo(1))}, intensiva desde {eur(lo(2))} y exterior desde {eur(lo(3))}, con IVA.",
  lead="Precios reales con IVA, qué incluye cada limpieza y qué hace que suba o baje.",
  chip="Precios", img="servicios-cabecera", alt="Limpieza del interior de una autocaravana",
  body=f"""<h3>1. Lo que más cuenta: el tamaño</h3><p>Una mini camper no se limpia igual que una integral: cuantos más metros, más superficies, más horas de trabajo. Por eso el precio va por tipo de vehículo.</p>
<div class="scroll" style="margin:14px 0 6px"><table><thead><tr><th>Vehículo</th><th>Interior estándar</th><th>Interior intensivo</th><th>Estándar + exterior básico</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note">Precios con IVA en nuestra base de San Martín de la Vega o en el recinto de Alcalá de Henares. A domicilio, +10 %.</p>
<h3>2. Estándar o intensiva</h3><p>La <b>estándar</b> (unas 4 h) es la limpieza completa que necesita la mayoría: salón, cocina, baño, dormitorio, suelos, cristales por dentro y frigorífico. La <b>intensiva</b> (una jornada, 7–8 h) es una puesta a punto: todo más a fondo, con tapicerías por inyección-extracción, ozono y desmontaje de asientos cuando es seguro. Es la indicada si ha estado parada meses, hay humedad u olores o la vas a vender.</p>
<h3>3. El exterior, como complemento</h3><p>El exterior siempre se añade a una limpieza interior: básico (unas 1 h) desde {eur(lo(3))} e intensivo (2–3 h, con mosquitos, chorretones, juntas y placas solares) desde {eur(lo(4))}. La combinación más pedida es estándar + exterior básico: de {eur(RATES[0][1]+RATES[0][3])} a {eur(RATES[7][1]+RATES[7][3])}.</p>
<h3>4. Qué puede subir el precio</h3><p>La antigüedad (+10 % de 5 a 10 años y +25 % con más de 10, porque plásticos y juntas piden más cuidado), los extras que elijas (tapicería suelta, colchones, ozono, plásticos) y hacerlo a domicilio (+10 %). Si viene con suciedad muy acumulada, lo vemos antes con tus fotos para que no haya sorpresas.</p>
<h3>5. Cómo pagar menos</h3><p>Si la limpias varias veces al año, los bonos ahorran un 7 %, 10 % o 12 %. Y si creas tu cuenta gratis, tienes un 10 % en tu primer servicio desde 150 €.</p>""",
  faq=[("¿Cuánto cuesta limpiar una autocaravana por dentro?", f"El interior estándar va de {eur(lo(1))} (mini camper) a {eur(hi(1))} (autocaravana integral), con IVA. La intensiva, de {eur(lo(2))} a {eur(hi(2))}."),
       ("¿Por qué una limpieza de autocaravana cuesta más que la de un coche?", "Porque es una vivienda: cocina, baño, dormitorio y salón. Son horas reales de trabajo con maquinaria profesional, productos para cada material y todo documentado con fotos y parte firmado.")],
  related=["guia-cada-cuanto-limpiar-autocaravana", "guia-limpieza-tapicerias-autocaravana"]),
 dict(slug="guia-limpieza-tapicerias-autocaravana",
  title="Cómo limpiar la tapicería de la autocaravana o la camper",
  desc="Cómo limpiar de verdad los asientos, sofás y colchones de la autocaravana o la camper: qué no hacer, por qué la inyección-extracción funciona y cuánto cuesta.",
  lead="Asientos, sofás y colchones: qué funciona, qué estropea y cuándo merece la pena hacerlo a fondo.",
  chip="Tapicerías", img="tapiceria", alt="Limpieza de tapicería por inyección-extracción",
  body="""<h3>1. Por qué la tapicería se ensucia por dentro</h3><p>En una autocaravana se come, se duerme y se viaja con mascotas. El sudor, la humedad y las migas no se quedan en la superficie: bajan al relleno, y ahí es donde nacen los olores y las manchas que vuelven.</p>
<h3>2. Lo que conviene evitar</h3><p>Empapar el tejido con agua y jabón (el relleno tarda días en secar y aparece la humedad), frotar con fuerza (abre las fibras y agranda la mancha) y los productos de cocina o con lejía, que destiñen.</p>
<h3>3. Qué hacer tú entre limpiezas</h3><p>Aspira con boquilla de tapicería cada pocos viajes, actúa rápido ante una mancha secando a toques con un paño, y ventila después de cada viaje. Unas fundas lavables en los asientos de cabina ayudan mucho.</p>
<h3>4. La limpieza a fondo: inyección-extracción</h3><p>Inyectamos agua con un producto adecuado al tejido y la extraemos al momento con la suciedad de dentro, no solo la de encima. El tejido queda húmedo, no empapado, y seca ventilando en pocas horas.</p>
<h3>5. Cuánto cuesta</h3><p>Un asiento 39 €, los asientos de cabina 69 € y cuatro plazas 129 €. Colchón individual 69 € y doble 99 €. Con la limpieza intensiva, las tapicerías y el ozono ya van incluidos.</p>""",
  faq=[("¿Cuánto tarda en secar la tapicería?", "Con inyección-extracción queda húmeda, no empapada: ventilando, en pocas horas está seca. En invierno o con mucha humedad, algo más."),
       ("¿Se pueden limpiar los colchones de la autocaravana?", "Sí, con el mismo método: sacamos sudor, ácaros y manchas de dentro. Colchón individual 69 € y doble 99 €, con IVA.")],
  related=["guia-quitar-olor-humedad-autocaravana", "guia-precio-limpieza-autocaravana"]),
]
TITLES = {"guia-cada-cuanto-limpiar-autocaravana": "¿Cada cuánto hay que limpiar una autocaravana?",
          "guia-preparar-autocaravana-invierno": "Cómo preparar la autocaravana para el invierno",
          "guia-quitar-olor-humedad-autocaravana": "Cómo quitar el olor a humedad de la autocaravana o la camper"}
for g in G: TITLES[g["slug"]] = g["title"]

for g in G:
    h = TPL
    t, d, u = g["title"], g["desc"], BASE + g["slug"]
    full = t + " | Efecto Mariposa"
    h = re.sub(r"<title>.*?</title>", f"<title>{H.escape(full, False)}</title>", h, 1)
    for pat in [r'(<meta name="description" content=")[^"]*(")', r'(<meta property="og:description" content=")[^"]*(")']:
        h = re.sub(pat, lambda m: m.group(1) + H.escape(d) + m.group(2), h, 1)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1) + H.escape(full) + m.group(2), h, 1)
    h = h.replace(BASE + "guia-cada-cuanto-limpiar-autocaravana", u)
    # JSON-LD
    art = {"@context": "https://schema.org", "@type": "Article", "headline": t, "description": d, "inLanguage": "es",
           "author": {"@type": "Organization", "name": "Efecto Mariposa Clean", "url": BASE},
           "publisher": {"@type": "Organization", "name": "Efecto Mariposa Clean", "logo": {"@type": "ImageObject", "url": BASE + "img/logo.webp"}},
           "datePublished": "2026-12-21", "dateModified": "2026-12-21", "mainEntityOfPage": u, "image": BASE + f"img/{g['img']}.webp"}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Inicio", "item": BASE}, {"@type": "ListItem", "position": 2, "name": "Guías", "item": BASE + "guias"},
        {"@type": "ListItem", "position": 3, "name": t, "item": u}]}
    fq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g["faq"]]}
    lds = re.findall(r'<script type="application/ld\+json">.*?</script>', h, re.S)
    for old, new in zip(lds, [art, bc, fq]):
        h = h.replace(old, '<script type="application/ld+json">' + json.dumps(new, ensure_ascii=False) + "</script>", 1)
    # hero
    m_img = "img/" + g["img"] + ("-m" if (R / f"img/{g['img']}-m.webp").exists() else "") + ".webp"
    h = h.replace('srcset="img/cab-cadacuanto-m.webp"', f'srcset="{m_img}"').replace('src="img/cab-cadacuanto.webp"', f'src="img/{g["img"]}.webp"')
    h = h.replace('alt="Calendario sobre la mesa de una autocaravana"', f'alt="{g["alt"]}"')
    h = h.replace("<b>Frecuencia</b><span>Guía práctica</span>", f"<b>{g['chip']}</b><span>Guía práctica</span>")
    h = h.replace('aria-label="¿Cada cuánto hay que limpiar una autocaravana?"', f'aria-label="{H.escape(t)}"')
    h = h.replace("› ¿Cada cuánto hay que limpiar una autocaravana?</div>", f"› {H.escape(t, False)}</div>")
    h = h.replace("<h1>¿Cada cuánto hay que limpiar una autocaravana?</h1>", f"<h1>{H.escape(t, False)}</h1>")
    h = re.sub(r'<p class="lead">Depende de cuánto la uses[^<]*</p>', f'<p class="lead">{g["lead"]}</p>', h, 1)
    # cuerpo
    a = h.index('<section class="band"><div class="wrap" style="max-width:820px">') + len('<section class="band"><div class="wrap" style="max-width:820px">')
    b = h.index('<div class="promo-band"', a)
    h = h[:a] + "\n" + g["body"] + "\n " + h[b:]
    a = h.index('<h2 style="margin-top:40px">Preguntas frecuentes</h2>'); b = h.index('<p style="margin-top:28px">Más guías:', a)
    h = h[:a] + '<h2 style="margin-top:40px">Preguntas frecuentes</h2>' + "".join(f"<details><summary>{q}</summary><p>{x}</p></details>" for q, x in g["faq"]) + "\n " + h[b:]
    a = h.index('<p style="margin-top:28px">Más guías:'); b = h.index("</p>", a) + 4
    h = h[:a] + '<p style="margin-top:28px">Más guías: ' + " · ".join(f'<a href="{s}.html">{TITLES[s]}</a>' for s in g["related"]) + "</p>" + h[b:]
    (R / f"{g['slug']}.html").write_text(h, encoding="utf-8")
    print("ok", g["slug"])

# Tarjetas en guias.html
p = R / "guias.html"; h = p.read_text(encoding="utf-8")
for g in G:
    if f'href="{g["slug"]}.html"' in h: continue
    card = f'<a class="card rv" href="{g["slug"]}.html" style="text-decoration:none;padding:22px"><h3 style="margin-top:0">{g["title"]}</h3><p style="margin:0;color:var(--soft)">{g["desc"]}</p></a>'
    i = h.index('<a class="card rv" href="guia-')
    h = h[:i] + card + h[i:]
p.write_text(h, encoding="utf-8")
# Sitemap
p = R / "sitemap.xml"; s = p.read_text(encoding="utf-8")
for g in G:
    loc = BASE + g["slug"]
    if loc not in s: s = s.replace("</urlset>", f"<url><loc>{loc}</loc><lastmod>2026-12-21</lastmod></url></urlset>")
p.write_text(s, encoding="utf-8")
# llms.txt
p = R / "llms.txt"; s = p.read_text(encoding="utf-8")
for g in G:
    line = f"- [{g['title']}]({BASE}{g['slug']})"
    if line not in s:
        i = s.find("- [¿Cada cuánto hay que limpiar")
        s = (s[:i] + line + "\n" + s[i:]) if i >= 0 else s + "\n" + line + "\n"
p.write_text(s, encoding="utf-8")
