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
