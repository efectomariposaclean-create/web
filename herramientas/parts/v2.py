BODY = "M60,310 L60,105 Q60,82 84,82 L770,82 Q800,82 802,110 L804,140 Q805,152 792,154 L748,156 L828,214 Q850,222 852,246 L854,296 Q854,312 838,312 Z"

def wheel(cx, cls=""):
    return (f'<g class="{cls}"><circle cx="{cx}" cy="318" r="36" fill="#0e1733"/><circle cx="{cx}" cy="318" r="19" fill="#c9ced9"/>'
            f'<g stroke="#8b93a7" stroke-width="3"><line x1="{cx-17}" y1="318" x2="{cx+17}" y2="318"/><line x1="{cx}" y1="301" x2="{cx}" y2="335"/></g><circle cx="{cx}" cy="318" r="6" fill="#18264f"/></g>')

HERO_SVG = f'''<svg viewBox="0 0 900 400" role="img" aria-label="Ilustración de una autocaravana">
<defs><linearGradient id="hs" x1="0" x2="1"><stop offset="0" stop-color="#e7cf91"/><stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="#a8842f"/></linearGradient>
<filter id="hg"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
<g filter="url(#hg)" fill="none" stroke="url(#hs)" stroke-width="3" stroke-linejoin="round">
 <path class="x-stroke" d="{BODY}" fill="rgba(255,255,255,.04)"/>
 <path class="x-stroke" d="M748,156 L760,214 L828,214" />
 <rect class="x-stroke" x="110" y="120" width="120" height="60" rx="14"/>
 <rect class="x-stroke" x="560" y="120" width="110" height="60" rx="14"/>
 <rect class="x-stroke" x="300" y="112" width="70" height="170" rx="10"/>
 <path class="x-stroke" d="M300,66 h150 v16 h-150z M560,70 h60 v12 h-60z"/>
 <path class="x-stroke" d="M80,250 H290 M380,250 H540" stroke-opacity=".5"/>
</g>
<g class="x-wheel">{wheel(200)}</g><g class="x-wheel">{wheel(700)}</g>
<g stroke="#e7cf91" stroke-width="3" stroke-linecap="round" opacity=".7"><line x1="0" y1="200" x2="-60" y2="200"/><line x1="10" y1="240" x2="-90" y2="240"/><line x1="0" y1="280" x2="-40" y2="280"/></g>
</svg>'''

ZONES = [  # id, x, y, w, h (resaltado)
 ("cab",700,100,150,210),("salon",540,100,158,210),("cocina",350,100,132,210),("frigo",484,100,54,210),
 ("bano",245,100,102,210),("dormi",64,100,178,210),("techo",280,52,360,40),("carro",40,270,820,90),("ozono",64,96,780,214)]
HOTS = [("cab",1,780,236),("salon",2,615,196),("cocina",3,410,196),("frigo",4,511,166),("bano",5,295,196),("dormi",6,150,170),("techo",7,375,52),("carro",8,120,300),("ozono",9,470,126)]

def explore_svg():
    z = "".join(f'<rect class="x-zone" data-z="{i}" x="{x}" y="{y}" width="{w}" height="{h}" rx="10"/>' for i,x,y,w,h in ZONES)
    h = "".join(f'<g class="x-hot" data-z="{i}" tabindex="0" role="button" aria-label="Zona {n}"><circle class="p" cx="{x}" cy="{y}" r="13"/><circle class="r" cx="{x}" cy="{y}" r="15"/><text x="{x}" y="{y}">{n}</text></g>' for i,n,x,y in HOTS)
    return f'''<svg viewBox="0 0 900 400" role="img" aria-label="Autocaravana en corte con sus zonas de limpieza">
<defs><clipPath id="cb"><path d="{BODY}"/></clipPath><linearGradient id="bw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#eef1f6"/></linearGradient></defs>
<ellipse cx="450" cy="356" rx="420" ry="12" fill="#18264f" opacity=".12"/>
<path d="{BODY}" fill="url(#bw)" stroke="#18264f" stroke-width="3"/>
<g clip-path="url(#cb)">
 <rect x="64" y="96" width="684" height="214" fill="#fbf7ef"/>
 <path d="M748,156 L828,214 L852,246 V310 H700 V160 Z" fill="#eaf1f8"/>
 <rect x="60" y="292" width="800" height="22" fill="#d9cdb4"/>
 <g fill="#18264f" opacity=".15"><rect x="242" y="96" width="4" height="200"/><rect x="346" y="96" width="4" height="200"/><rect x="696" y="96" width="4" height="200"/></g>
 <rect x="80" y="230" width="150" height="40" rx="10" fill="#c9b98f"/><rect x="88" y="214" width="40" height="22" rx="8" fill="#fff" stroke="#c9b98f"/><rect x="80" y="262" width="150" height="30" fill="#a8842f" opacity=".5"/>
 <rect x="110" y="118" width="110" height="52" rx="12" fill="#bcd6ea" stroke="#18264f" stroke-width="2"/>
 <rect x="256" y="120" width="40" height="150" rx="6" fill="#dfe9f2" stroke="#9fb3c8"/><path d="M262,120 v150" stroke="#9fb3c8"/><circle cx="276" cy="132" r="6" fill="#9fb3c8"/>
 <path d="M310,292 v-30 q0,-10 12,-10 h12 q8,0 8,10 v30z" fill="#fff" stroke="#9fb3c8" stroke-width="2"/>
 <rect x="352" y="236" width="128" height="56" fill="#8b6f3d"/><rect x="350" y="228" width="132" height="10" rx="3" fill="#18264f"/><rect x="366" y="222" width="34" height="8" rx="3" fill="#c9ced9"/><circle cx="440" cy="225" r="6" fill="#444"/><circle cx="460" cy="225" r="6" fill="#444"/>
 <rect x="356" y="120" width="120" height="46" rx="6" fill="#a8842f" opacity=".55"/>
 <rect x="487" y="136" width="48" height="156" rx="6" fill="#e9edf3" stroke="#9fb3c8" stroke-width="2"/><line x1="487" y1="200" x2="535" y2="200" stroke="#9fb3c8" stroke-width="2"/><rect x="527" y="160" width="3" height="22" fill="#9fb3c8"/>
 <rect x="560" y="118" width="110" height="52" rx="12" fill="#bcd6ea" stroke="#18264f" stroke-width="2"/>
 <rect x="590" y="232" width="56" height="8" rx="3" fill="#8b6f3d"/><rect x="615" y="240" width="6" height="52" fill="#8b6f3d"/>
 <rect x="548" y="246" width="38" height="46" rx="8" fill="#18264f"/><rect x="652" y="246" width="38" height="46" rx="8" fill="#18264f"/>
 <rect x="720" y="230" width="36" height="62" rx="9" fill="#18264f"/><rect x="714" y="206" width="16" height="40" rx="6" fill="#18264f"/>
 <circle cx="790" cy="232" r="16" fill="none" stroke="#18264f" stroke-width="5"/>
</g>
<rect x="300" y="66" width="150" height="16" rx="3" fill="#1f3a6e"/><g stroke="#7fa6d6" stroke-width="1.5"><line x1="337" y1="66" x2="337" y2="82"/><line x1="375" y1="66" x2="375" y2="82"/><line x1="412" y1="66" x2="412" y2="82"/></g>
<rect x="560" y="70" width="60" height="12" rx="4" fill="#bcd6ea" stroke="#18264f" stroke-width="2"/>
{wheel(200)}{wheel(700)}
<rect x="842" y="262" width="12" height="16" rx="3" fill="#f3d27a"/>
{z}{h}
</svg>'''

EXPLORE_SVG = explore_svg()

# ======== Explorador multi-vehículo ========
def W(cx, cy=318, r=36):
    return (f'<g><circle cx="{cx}" cy="{cy}" r="{r}" fill="#0e1733"/><circle cx="{cx}" cy="{cy}" r="{r*.53:.0f}" fill="#c9ced9"/>'
            f'<g stroke="#8b93a7" stroke-width="3"><line x1="{cx-r*.47:.0f}" y1="{cy}" x2="{cx+r*.47:.0f}" y2="{cy}"/><line x1="{cx}" y1="{cy-r*.47:.0f}" x2="{cx}" y2="{cy+r*.47:.0f}"/></g><circle cx="{cx}" cy="{cy}" r="{r*.17:.0f}" fill="#18264f"/></g>')

def hots(lst):
    return "".join(f'<g class="x-hot" data-z="{i}" tabindex="0" role="button" aria-label="Zona {n}"><circle class="p" cx="{x}" cy="{y}" r="13"/><circle class="r" cx="{x}" cy="{y}" r="15"/><text x="{x}" y="{y}">{n}</text></g>' for n,(i,x,y) in enumerate(lst,1))

def svg_wrap(label, body, inner, extra, hl, ground=356):
    return f'''<svg viewBox="0 0 900 400" role="img" aria-label="{label}">
<defs><clipPath id="cp{label.split()[0].lower()}"><path d="{body}"/></clipPath></defs>
<ellipse cx="450" cy="{ground}" rx="410" ry="12" fill="#18264f" opacity=".12"/>
<path d="{body}" fill="#fff" stroke="#18264f" stroke-width="3"/>
<g clip-path="url(#cp{label.split()[0].lower()})">{inner}</g>{extra}{hl}</svg>'''

# Autocaravana: el dibujo de antes, con sus puntos
MH_HOTS=[("cab",780,236),("salon",615,196),("cocina",410,196),("frigo",511,166),("bano",295,196),("dormi",150,170),("techo",375,52),("carro",120,300),("ozono",470,126)]
def mh():
    s = EXPLORE_SVG
    a = s.index('<rect class="x-zone"')
    return s[:a] + hots(MH_HOTS) + '</svg>'

CAMPER_B="M90,300 L90,150 Q92,110 132,108 L640,104 Q690,104 722,140 L792,205 Q818,212 820,240 L822,292 Q822,306 808,306 Z"
def camper():
    inner='''<rect x="92" y="100" width="640" height="210" fill="#fbf7ef"/><path d="M640,104 Q690,104 722,140 L792,205 L822,240 V310 H560 V104 Z" fill="#eaf1f8"/>
<rect x="88" y="290" width="740" height="20" fill="#d9cdb4"/>
<rect x="110" y="220" width="160" height="40" rx="10" fill="#c9b98f"/><rect x="110" y="190" width="26" height="70" rx="8" fill="#a8842f" opacity=".7"/><rect x="110" y="258" width="160" height="32" fill="#8b6f3d" opacity=".6"/>
<rect x="290" y="226" width="140" height="64" fill="#8b6f3d"/><rect x="288" y="218" width="144" height="10" rx="3" fill="#18264f"/><rect x="306" y="212" width="30" height="8" rx="3" fill="#c9ced9"/><circle cx="392" cy="214" r="6" fill="#444"/>
<rect x="290" y="126" width="140" height="40" rx="6" fill="#a8842f" opacity=".5"/>
<rect x="150" y="124" width="100" height="44" rx="12" fill="#bcd6ea" stroke="#18264f" stroke-width="2"/>
<rect x="590" y="222" width="34" height="68" rx="9" fill="#18264f"/><rect x="584" y="196" width="16" height="40" rx="6" fill="#18264f"/><circle cx="700" cy="226" r="16" fill="none" stroke="#18264f" stroke-width="5"/>
<rect x="460" y="120" width="8" height="180" fill="#18264f" opacity=".15"/>'''
    extra=f'''<path d="M200,106 L232,64 L560,64 L604,104" fill="#f6efe1" stroke="#18264f" stroke-width="3" stroke-linejoin="round"/><path d="M250,70 v30 M300,70 v34 M350,70 v34 M400,70 v34 M450,70 v34 M500,70 v34" stroke="#c9b98f" stroke-width="2"/>
{W(220)}{W(690)}<rect x="808" y="250" width="12" height="16" rx="3" fill="#f3d27a"/>'''
    return svg_wrap("Camper en corte", CAMPER_B, inner, extra, hots([("cab",700,250),("cama",190,200),("mueble",360,190),("techo",400,60),("carro",130,290),("ozono",520,150)]))

CARAV_B="M80,300 L80,120 Q80,92 110,92 L690,92 Q730,92 740,130 L752,282 Q752,300 732,300 Z"
def caravana():
    inner='''<rect x="80" y="92" width="680" height="210" fill="#fbf7ef"/><rect x="78" y="284" width="680" height="18" fill="#d9cdb4"/>
<rect x="95" y="226" width="150" height="40" rx="10" fill="#c9b98f"/><rect x="102" y="210" width="40" height="22" rx="8" fill="#fff" stroke="#c9b98f"/><rect x="95" y="262" width="150" height="24" fill="#a8842f" opacity=".5"/>
<rect x="120" y="116" width="100" height="48" rx="12" fill="#bcd6ea" stroke="#18264f" stroke-width="2"/>
<rect x="262" y="116" width="36" height="150" rx="6" fill="#dfe9f2" stroke="#9fb3c8"/><path d="M310,284 v-28 q0,-10 12,-10 h10 q8,0 8,10 v28z" fill="#fff" stroke="#9fb3c8" stroke-width="2"/>
<rect x="370" y="232" width="140" height="52" fill="#8b6f3d"/><rect x="368" y="224" width="144" height="10" rx="3" fill="#18264f"/><circle cx="470" cy="220" r="6" fill="#444"/><circle cx="490" cy="220" r="6" fill="#444"/>
<rect x="370" y="116" width="140" height="42" rx="6" fill="#a8842f" opacity=".5"/>
<rect x="560" y="116" width="120" height="50" rx="12" fill="#bcd6ea" stroke="#18264f" stroke-width="2"/>
<path d="M540,284 v-40 q0,-12 14,-12 h170 q14,0 14,12 v40z" fill="#18264f"/><rect x="600" y="226" width="80" height="8" rx="3" fill="#8b6f3d"/>
<g fill="#18264f" opacity=".15"><rect x="250" y="92" width="4" height="196"/><rect x="356" y="92" width="4" height="196"/><rect x="525" y="92" width="4" height="196"/></g>'''
    extra=f'''<path d="M752,286 L860,300" stroke="#18264f" stroke-width="7" stroke-linecap="round"/><circle cx="864" cy="300" r="9" fill="#18264f"/><rect x="826" y="300" width="8" height="26" fill="#18264f"/><circle cx="830" cy="332" r="9" fill="#0e1733"/>
<rect x="300" y="78" width="70" height="14" rx="4" fill="#bcd6ea" stroke="#18264f" stroke-width="2"/>{W(420)}'''
    return svg_wrap("Caravana en corte", CARAV_B, inner, extra, hots([("salon",640,200),("cocina",440,190),("bano",300,196),("dormi",170,180),("techo",335,64),("carro",690,292),("lanza",800,276)]))

CAR_B="M90,284 L95,220 Q100,198 130,192 L262,180 L342,122 Q362,108 392,108 L560,108 Q592,108 612,126 L694,182 L790,196 Q822,202 824,232 L824,272 Q824,288 808,288 Z"
def coche():
    inner='''<rect x="90" y="100" width="740" height="200" fill="#fff"/>
<path d="M352,130 L410,122 L410,182 L290,186 Z" fill="#bcd6ea" stroke="#18264f" stroke-width="2"/><path d="M425,120 L560,118 Q585,118 600,132 L650,182 L425,182 Z" fill="#bcd6ea" stroke="#18264f" stroke-width="2"/>
<rect x="330" y="176" width="70" height="40" rx="10" fill="#18264f" opacity=".85"/><rect x="470" y="170" width="70" height="46" rx="10" fill="#18264f" opacity=".85"/><circle cx="600" cy="172" r="14" fill="none" stroke="#18264f" stroke-width="4"/>
<rect x="110" y="198" width="140" height="40" rx="6" fill="#d9cdb4" opacity=".9"/>'''
    extra=f'''{W(225,290,42)}{W(690,290,42)}<rect x="808" y="214" width="14" height="14" rx="3" fill="#f3d27a"/><rect x="92" y="214" width="10" height="14" rx="3" fill="#d9534f"/>'''
    return svg_wrap("Coche", CAR_B, inner, extra, hots([("salpi",620,160),("asientos",440,196),("maletero",170,214),("pelos",360,200),("carro",225,250),("cristales",500,140)]), ground=338)

VAN_B="M80,302 L80,112 Q80,90 104,90 L640,90 Q672,90 692,120 L782,200 Q812,206 814,236 L816,292 Q816,306 802,306 Z"
def furgoneta():
    inner='''<rect x="80" y="90" width="740" height="220" fill="#f3efe6"/><path d="M640,90 Q672,90 692,120 L782,200 L816,236 V310 H600 V90 Z" fill="#eaf1f8"/>
<rect x="78" y="288" width="740" height="20" fill="#cfc6b3"/><rect x="590" y="96" width="8" height="196" fill="#18264f" opacity=".25"/>
<g fill="#c9b98f" stroke="#a8842f"><rect x="110" y="220" width="90" height="68"/><rect x="210" y="240" width="70" height="48"/><rect x="120" y="170" width="70" height="50"/></g>
<path d="M650,110 L700,130 L760,196 L650,196 Z" fill="#bcd6ea" stroke="#18264f" stroke-width="2"/>
<rect x="640" y="222" width="34" height="66" rx="9" fill="#18264f"/><rect x="634" y="196" width="16" height="40" rx="6" fill="#18264f"/><circle cx="728" cy="226" r="16" fill="none" stroke="#18264f" stroke-width="5"/>'''
    extra=f'''{W(210)}{W(690)}<rect x="802" y="250" width="12" height="16" rx="3" fill="#f3d27a"/>'''
    return svg_wrap("Furgoneta", VAN_B, inner, extra, hots([("cab",720,250),("carga",330,200),("carro",120,290),("cristales",705,160)]))

TRUCK_B="M560,306 L560,92 Q560,70 584,70 L800,70 Q832,70 836,102 L846,290 Q846,306 830,306 Z"
def camion():
    inner='''<rect x="560" y="70" width="290" height="240" fill="#fbf7ef"/>
<path d="M760,92 L828,92 Q836,92 838,104 L842,196 L760,196 Z" fill="#bcd6ea" stroke="#18264f" stroke-width="2"/>
<rect x="576" y="150" width="150" height="34" rx="10" fill="#c9b98f"/><rect x="576" y="180" width="150" height="10" fill="#a8842f" opacity=".6"/>
<rect x="680" y="222" width="38" height="70" rx="9" fill="#18264f"/><rect x="672" y="196" width="18" height="44" rx="6" fill="#18264f"/><circle cx="780" cy="222" r="18" fill="none" stroke="#18264f" stroke-width="5"/>
<rect x="566" y="290" width="280" height="16" fill="#d9cdb4"/>'''
    extra=f'''<rect x="90" y="258" width="472" height="26" rx="6" fill="#18264f"/><rect x="250" y="246" width="110" height="14" rx="4" fill="#5a6278"/>
<rect x="574" y="40" width="200" height="30" rx="10" fill="#f6efe1" stroke="#18264f" stroke-width="3"/>
{W(190)}{W(300)}{W(720)}<rect x="838" y="250" width="12" height="18" rx="3" fill="#f3d27a"/>'''
    return svg_wrap("Cabeza tractora", TRUCK_B, inner, extra, hots([("salpi",790,236),("litera",650,166),("asientos",700,256),("cristales",800,140),("carro",640,330)]))

VEHS=[("auto","Autocaravana",mh),("camper","Camper",camper),("caravana","Caravana",caravana),("coche","Coche",coche),("furgo","Furgoneta",furgoneta),("camion","Cabeza tractora",camion)]
def explore_multi(vs=None):
    L=[x for x in VEHS if vs is None or x[0] in vs]
    tabs="".join(f'<button type="button" class="x-vt{" on" if i==0 else ""}" data-v="{k}">{n}</button>' for i,(k,n,_) in enumerate(L))
    stages="".join(f'<div class="x-veh{" on" if i==0 else ""}" data-v="{k}">{f()}</div>' for i,(k,n,f) in enumerate(L))
    return tabs, stages
