# -*- coding: utf-8 -*-
"""Usa los vehículos «toca cada zona» de servicios.html (dibujos nuevos con foto en corte)
en las páginas que aún tenían el dibujo antiguo. Idempotente."""
import re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
srv = (R / "servicios.html").read_text(encoding="utf-8")
NAMES = {"auto":"Autocaravana","camper":"Camper","caravana":"Caravana","coche":"Coche","furgo":"Furgoneta","camion":"Cabeza tractora"}

def block(v):
    i = srv.index(f'<div class="x-veh')
    m = re.search(r'<div class="x-veh(?: on)?" data-v="%s">.*?</svg></div>' % v, srv, re.S)
    return m.group(0)

PAGES = {"cabezas-tractoras.html":["camion"], "limpieza-autocaravanas-madrid.html":["auto","caravana"],
         "limpieza-camper-madrid.html":["camper"], "limpieza-coches.html":["coche"]}
for fn, vs in PAGES.items():
    f = R / fn; h = f.read_text(encoding="utf-8")
    i = h.index('class="x-explore'); s = h.rfind('<section', 0, i); e = h.index('</section>', i)
    sec = h[s:e]
    blocks = "".join(re.sub(r'class="x-veh(?: on)?"', 'class="x-veh on"' if k == 0 else 'class="x-veh"', block(v), 1) for k, v in enumerate(vs))
    tabs = ('<div class="x-vtabs" role="tablist">' + "".join(f'<button type="button" class="x-vt{" on" if k==0 else ""}" data-v="{v}">{NAMES[v]}</button>' for k, v in enumerate(vs)) + '</div>') if len(vs) > 1 else ""
    head = re.search(r'<div style="text-align:center[^"]*">.*?</div></div>', sec, re.S).group(0)
    new = (f'<section class="band" id="explora"><div class="wrap">\n {head}\n {tabs}\n'
           f' <div class="x-explore"><div><div class="x-van"><div class="x-stage">{blocks}</div><span class="x-floor"></span></div>'
           f'<div class="x-dots" id="xdots"></div></div><div class="x-panel" id="xpanel" aria-live="polite"></div></div>\n</div>')
    h = h[:s] + new + h[e:]
    f.write_text(h, encoding="utf-8"); print("ok", fn, vs)
