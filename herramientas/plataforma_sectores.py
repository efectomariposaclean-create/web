# -*- coding: utf-8 -*-
"""Copia la muestra del área de empresa (empresas.html) a las páginas de sector. Idempotente."""
import re, pathlib, glob
R = pathlib.Path(__file__).resolve().parent.parent
emp = (R / "empresas.html").read_text(encoding="utf-8")
s = emp.index('<section class="band x-app x-plat" id="plataforma">'); PLAT = emp[s:emp.index("</section>", s)+10]
for fn in glob.glob(str(R / "*.html")):
    f = pathlib.Path(fn)
    if f.name == "empresas.html": continue
    h = f.read_text(encoding="utf-8")
    m = re.search(r'<section class="band x-app[^"]*"[^>]*>(?:(?!</section>).)*?control total.*?</section>', h, re.S)
    if not m: continue
    h = h.replace(m.group(0), PLAT, 1); f.write_text(h, encoding="utf-8"); print("ok", f.name)
