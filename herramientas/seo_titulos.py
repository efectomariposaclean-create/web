# -*- coding: utf-8 -*-
"""SEO: títulos (≈60 car.) y descripciones (≤155) por página, igual en og:/twitter:. Idempotente."""
import re, pathlib, html as H
R = pathlib.Path(__file__).resolve().parent.parent
B = " | Efecto Mariposa"
TOWNS = {"alcala-de-henares": "Alcalá de Henares", "aranjuez": "Aranjuez", "ciempozuelos": "Ciempozuelos", "getafe": "Getafe",
         "madrid-capital": "Madrid capital", "parla": "Parla", "pinto": "Pinto", "rivas-vaciamadrid": "Rivas-Vaciamadrid", "valdemoro": "Valdemoro"}
T = {
 "index.html": ("Limpieza de autocaravanas y campers en Madrid" + B, None),
 "servicios.html": ("Limpieza de autocaravanas: servicios y precios" + B, None),
 "limpieza-autocaravanas-madrid.html": ("Limpieza de autocaravanas y caravanas en Madrid" + B, None),
 "limpieza-camper-madrid.html": ("Limpieza de campers y furgonetas camper en Madrid" + B, None),
 "limpieza-coches.html": ("Limpieza de coches a domicilio en Madrid" + B, None),
 "tratamiento-ozono.html": ("Ozono para autocaravanas y campers en Madrid" + B, None),
 "bonos.html": ("Bonos de limpieza para autocaravanas" + B, None),
 "tarjeta-regalo.html": ("Tarjeta regalo de limpieza de autocaravanas" + B,
   "Regala una limpieza profesional de autocaravana, camper o caravana en Madrid: tarjetas Esencial, Completa y Premium o importe libre, digital o en caja regalo."),
 "empresas.html": ("Limpieza de vehículos para empresas en Madrid" + B, None),
 "flotas.html": ("Limpieza de flotas de empresa en Madrid" + B,
   "Limpieza de flotas en Madrid: furgonetas, vehículos industriales, cabezas tractoras, autobuses y autocaravanas de alquiler, en vuestras instalaciones."),
 "cabezas-tractoras.html": ("Limpieza de camiones y cabezas tractoras en Madrid" + B, None),
 "limpieza-autobuses.html": ("Limpieza de autobuses y autocares en Madrid" + B, None),
 "limpieza-alquiler-autocaravanas.html": ("Limpieza para alquiler de autocaravanas en Madrid" + B, None),
 "limpieza-concesionarios.html": ("Limpieza para concesionarios y compraventas en Madrid" + B, None),
 "limpieza-rent-a-car-renting.html": ("Limpieza para rent a car y renting en Madrid" + B, None),
 "limpieza-autoescuelas.html": ("Limpieza de coches de autoescuela en Madrid" + B, None),
 "limpieza-vtc-taxi.html": ("Limpieza de coches VTC y taxi en Madrid" + B, None),
 "colaboradores.html": ("Gana dinero extra recomendándonos" + B,
   "Recomienda la limpieza profesional de autocaravanas, campers, coches y furgonetas de Efecto Mariposa y gana hasta un 15 % de lo que facturen. Cobras cada mes."),
 "guia-quitar-olor-humedad-autocaravana.html": ("Cómo quitar el olor a humedad de la autocaravana" + B, None),
 "sobre-nosotros.html": ("Sobre nosotros: limpieza de vehículos en Madrid" + B, None),
 "presupuesto.html": ("Calcula el precio de tu limpieza" + B, None),
}
for slug, n in TOWNS.items():
    T[f"limpieza-autocaravanas-{slug}.html"] = (f"Limpieza de autocaravanas en {n}" + B,
      f"Limpiamos autocaravanas, campers, caravanas y coches en {n}, a domicilio o en nuestra base. Interior, exterior, tapicerías y ozono. Calcula tu precio online.")
def sub(h, pat, val):
    return re.sub(pat, lambda m: m.group(1) + H.escape(val, quote=True) + m.group(2), h, count=1)
for f, (t, d) in T.items():
    p = R / f; h = p.read_text(encoding="utf-8")
    h = re.sub(r"<title>.*?</title>", "<title>" + H.escape(t, quote=False) + "</title>", h, count=1)
    h = sub(h, r'(<meta property="og:title" content=")[^"]*(")', t)
    h = sub(h, r'(<meta name="twitter:title" content=")[^"]*(")', t)
    if d:
        h = sub(h, r'(<meta name="description" content=")[^"]*(")', d)
        h = sub(h, r'(<meta property="og:description" content=")[^"]*(")', d)
        h = sub(h, r'(<meta name="twitter:description" content=")[^"]*(")', d)
    p.write_text(h, encoding="utf-8")
    print(len(t), len(d or ""), f)
