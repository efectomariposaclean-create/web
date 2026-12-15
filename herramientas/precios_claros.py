# -*- coding: utf-8 -*-
"""Precios claros: niveles (Mantenimiento, Estándar ★, Intensivo) + exterior + combinación,
«Por qué este precio» y 2 preguntas frecuentes. Los precios se leen de js/site.js (RATES),
la misma tabla que la app. Idempotente."""
import re, json, pathlib, glob
R = pathlib.Path(__file__).resolve().parent.parent
js = (R / "js/site.js").read_text(encoding="utf-8")
RATES = json.loads(re.search(r"const RATES=(\[\[.*?\]\]);", js).group(1))
NAMES = json.loads(re.search(r"const NAMES=(\[.*?\]);", js).group(1))
TAP4, OZ = 129, 49
def eur(x): x = round(x, 2); return (f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")).replace(",00", "") + " €"

TX = dict(
 man="Repaso de todo el interior entre limpiezas, con el vehículo en buen estado y un máximo de 60 días desde la última.",
 std="Salón, cocina, baño, dormitorio, suelos y cristales por dentro, y frigorífico. La limpieza completa que necesita la mayoría.",
 int="Todo lo del estándar más a fondo, con tapicerías por inyección-extracción, ozono y desmontaje de asientos cuando es seguro. Para vehículos parados meses, con humedad u olores, o antes de venderlos.",
 exb="Lavado a presión de carrocería, cristales y llantas, y secado completo, techo incluido.",
 exi="Lo del básico con detalle: mosquitos del frontal, chorretones negros, juntas, marcos de ventanas y puertas y placas solares, cuidando siliconas y cierres. Siempre limpieza, no reparación.")

def ejemplo(i):
    std, inn = RATES[i][1], RATES[i][2]; sep = std + TAP4 + OZ; d = inn - sep
    base = f"<b>{NAMES[i]}:</b> estándar {eur(std)} + tapicería cuatro plazas {eur(TAP4)} + ozono {eur(OZ)} = {eur(sep)} por separado. "
    return base + (f"El intensivo ({eur(inn)}), <b>por solo {eur(d)} más</b>: todo a fondo durante una jornada completa y desmontaje de asientos incluido." if d > 0
                   else f"Con el intensivo ({eur(inn)}) <b>te ahorras {eur(-d)}</b> y lo tienes todo a fondo, con desmontaje de asientos incluido.")

def niveles(sub, kick, h2):
    m = [min(RATES[i][c] for i in sub) for c in range(5)]
    lo, hi = sub[0], sub[-1]
    qi = lambda t: f'<details class="qi" style="margin:8px 0 0"><summary>¿Qué incluye?</summary><p>{t}</p></details>'
    return (f'<div class="wrap"><p class="kick">{kick}</p><h2>{h2}</h2><div class="orn">✦</div><p class="lead" style="text-align:center;margin:0 auto 18px;max-width:640px">El precio depende del tamaño del vehículo. Todos los precios con IVA incluido.</p><div class="levels">\n'
     f' <article class="lv rv"><p class="kick" style="margin:0">Para clientes habituales</p><h3>Mantenimiento</h3><div class="price"><small>desde</small> {eur(m[0])}</div>\n'
     f'  <p class="for">Repaso entre limpiezas</p><ul class="ticks"><li>Todo el interior, repasado</li><li>Vehículo en buen estado</li><li>Máx. 60 días desde la última</li><li class="no">Sin desmontajes ni extracción</li></ul>\n'
     f'  <p class="time">Tras tu primera limpieza</p>{qi(TX["man"])}</article>\n'
     f' <article class="lv rec rv"><span class="badge">★ El más pedido</span><h3>Estándar</h3><div class="price"><small>desde</small> {eur(m[1])}</div>\n'
     f'  <p class="for">La limpieza completa que necesita la mayoría</p><ul class="ticks"><li>Salón, cocina, baño y dormitorio</li><li>Suelos y cristales por dentro</li><li>Frigorífico</li><li>Manchas habituales y huecos accesibles</li></ul>\n'
     f'  <p class="time">Unas 4 h de trabajo</p>{qi(TX["std"])}</article>\n'
     f' <article class="lv rv"><p class="kick" style="margin:0">Puesta a punto</p><h3>Intensivo</h3><div class="price"><small>desde</small> {eur(m[2])}</div>\n'
     f'  <p class="for">Parado meses, humedad u olores, o antes de venderlo</p><ul class="ticks"><li>Todo lo del estándar, más a fondo</li><li>Tapicerías por inyección-extracción</li><li>Ozono incluido</li><li>Desmontaje de asientos cuando es seguro</li></ul>\n'
     f'  <p class="time">Una jornada (7–8 h)</p>{qi(TX["int"])}</article>\n</div>\n'
     f'<div class="lvx"><article><h4>Exterior básico · unas 1 h</h4><div class="pr">desde {eur(m[3])}</div><p>{TX["exb"]}</p><p><i>Se añade a tu limpieza interior.</i></p></article>'
     f'<article><h4>Exterior intensivo · 2–3 h</h4><div class="pr">desde {eur(m[4])}</div><p>{TX["exi"]}</p><p><i>Se añade a tu limpieza interior.</i></p></article></div>\n'
     f'<div class="combo">⭐ <b>Combinación recomendada:</b> interior estándar + exterior básico, desde {eur(RATES[lo][1]+RATES[lo][3])} ({NAMES[lo].lower()}) hasta {eur(RATES[hi][1]+RATES[hi][3])} ({NAMES[hi].lower()}), IVA incluido. <a href="presupuesto.html" style="color:#e7cf91">Calcula el tuyo ›</a></div></div>')

def porque(sub, alt=False):
    ej = [sub[-1], sub[0]]
    pts = [("⏱️", "Horas reales de trabajo", "Unas 4 h el estándar y una jornada completa el intensivo."),
           ("🧰", "Maquinaria profesional", "Inyección-extracción, generador de ozono, hidrolimpiadora y generador eléctrico propio."),
           ("🧴", "Productos para cada material", "Tejidos, metacrilato, siliconas y juntas."),
           ("📸", "Todo documentado", "Fotos de antes y después, parte firmado y seguro de responsabilidad civil."),
           ("🚐", "Vamos nosotros", "No mueves el vehículo ni pierdes el día.")]
    return ('<section class="band'+(' alt' if alt else '')+'" id="por-que-precio"><div class="wrap"><p class="kick">Transparencia</p><h2>Qué hay detrás de cada precio</h2><div class="orn">✦</div>'
            '<p class="lead" style="text-align:center;margin:0 auto;max-width:640px">Limpiamos una vivienda, no un coche.</p><div class="why">'
            + "".join(f'<article class="rv"><i>{a}</i><b>{b}</b><span>{c}</span></article>' for a, b, c in pts) + '</div>'
            + "".join(f'<p class="ejint">{ejemplo(i)}</p>' for i in ej) + '</div></section>')

FAQ = [("¿Qué diferencia hay entre limpieza estándar e intensiva?",
        "La estándar (unas 4 h) es la limpieza completa que necesita la mayoría: salón, cocina, baño, dormitorio, suelos y cristales por dentro, y frigorífico. La intensiva (una jornada, 7–8 h) es una puesta a punto: todo lo del estándar más a fondo, con tapicerías por inyección-extracción, ozono y desmontaje de asientos cuando es seguro. Es la indicada si el vehículo ha estado parado meses, tiene humedad u olores o lo vas a vender."),
       ("¿Por qué cuesta lo que cuesta limpiar una autocaravana?",
        "Porque limpiamos una vivienda, no un coche: son horas reales de trabajo (unas 4 h el estándar, una jornada el intensivo), con maquinaria profesional (inyección-extracción, ozono, hidrolimpiadora y generador propio), productos para cada material, todo documentado con fotos, parte firmado y seguro de responsabilidad civil, y vamos nosotros, sin que muevas el vehículo. " + re.sub("<[^>]+>", "", ejemplo(7)))]

PAGES = {"servicios.html": (list(range(8)), r'<p class="kick">Limpieza interior</p><h2>Elige el nivel</h2>', "Limpieza interior", "Elige el nivel", True),
         "limpieza-autocaravanas-madrid.html": ([3, 4, 5, 6, 7], r'<p class="kick">Niveles</p><h2>Elige la limpieza</h2>', "Autocaravanas y caravanas", "Elige la limpieza", True),
         "limpieza-camper-madrid.html": ([0, 1, 2], r'<p class="kick">Niveles</p><h2>Elige la limpieza</h2>', "Campers", "Elige la limpieza", True)}
for fn, (sub, pat, kick, h2, faq) in PAGES.items():
    f = R / fn; h = f.read_text(encoding="utf-8")
    m = re.search(pat, h) or re.search(r'data-niveles="1"', h)
    assert m, fn
    s = h.rfind("<section", 0, m.start()); e = h.index("</section>", m.start())
    open_tag = h[s:h.index(">", s) + 1]
    if "data-niveles" not in open_tag: open_tag = open_tag[:-1] + ' data-niveles="1">'
    h = h[:s] + open_tag + niveles(sub, kick, h2) + h[e:]
    # Por qué este precio, justo después
    end = h.index("</section>", s) + len("</section>")
    if 'id="por-que-precio"' in h:
        a = h.rfind('<section', 0, h.index('id="por-que-precio"')); b = h.index("</section>", a) + 10
        h = h[:a] + h[b:]
        end = h.index("</section>", s) + len("</section>")
    h = h[:end] + "\n" + porque(sub, "alt" not in open_tag) + h[end:]
    if faq:
        for q, a in FAQ:
            if q in h: continue
            i = h.rfind("</details></div>")
            h = h[:i] + f"</details><details><summary>{q}</summary><p>{a}</p>" + h[i:]
            mm = re.search(r'("@type": "FAQPage", "mainEntity": \[)(.*?)(\]\}</script>)', h, re.S)
            ent = json.dumps({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}, ensure_ascii=False)
            h = h[:mm.end(2)] + ", " + ent + h[mm.end(2):]
    f.write_text(h, encoding="utf-8"); print("ok", fn)
