/* Efecto Mariposa · diseño v2: profundidad, partículas e interacción */
(function(){
"use strict";
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const calm=matchMedia("(prefers-reduced-motion: reduce)").matches;
const fine=matchMedia("(pointer: fine)").matches;

/* ---------- Hero: capas con profundidad ---------- */
const scene=$(".x-scene");
if(scene&&!calm){
  const L=$$(".x-layer");let tx=0,ty=0,cx=0,cy=0,raf=0;
  const apply=()=>{cx+=(tx-cx)*.12;cy+=(ty-cy)*.12;L.forEach(l=>{const d=+l.dataset.d||0;l.style.transform=`translate3d(${cx*d}px,${cy*d}px,0) rotateY(${cx*d*.04}deg) rotateX(${-cy*d*.04}deg)`});if(Math.abs(tx-cx)+Math.abs(ty-cy)>.05)raf=requestAnimationFrame(apply);else raf=0};
  const set=(x,y)=>{tx=x;ty=y;if(!raf)raf=requestAnimationFrame(apply)};
  const hero=$(".x-hero");
  hero.addEventListener("pointermove",e=>{const r=hero.getBoundingClientRect();set((e.clientX-r.left)/r.width*2-1,(e.clientY-r.top)/r.height*2-1)});
  hero.addEventListener("pointerleave",()=>set(0,0));
  addEventListener("deviceorientation",e=>{if(e.gamma==null)return;set(Math.max(-1,Math.min(1,e.gamma/25)),Math.max(-1,Math.min(1,(e.beta-45)/25)))},{passive:true});
}

/* ---------- Pompas de jabón ---------- */
if(!calm)$$(".x-bubbles").forEach(cv=>{
  const ctx=cv.getContext("2d");let W,H,B=[],run=false;
  const size=()=>{const r=cv.getBoundingClientRect(),d=Math.min(2,devicePixelRatio||1);W=r.width;H=r.height;cv.width=W*d;cv.height=H*d;ctx.setTransform(d,0,0,d,0,0)};
  size();addEventListener("resize",size);
  const n=Math.round((innerWidth<700?10:30)*(cv.closest(".pagehead")?.6:1));
  for(let i=0;i<n;i++)B.push({x:Math.random()*W,y:Math.random()*H,r:4+Math.random()*16,s:.2+Math.random()*.6,w:Math.random()*6.28,h:Math.random()*360});
  const tick=()=>{if(!run)return;ctx.clearRect(0,0,W,H);
    for(const b of B){b.y-=b.s;b.w+=.02;b.x+=Math.sin(b.w)*.4;if(b.y<-30){b.y=H+30;b.x=Math.random()*W}
      const g=ctx.createRadialGradient(b.x-b.r*.35,b.y-b.r*.35,b.r*.1,b.x,b.y,b.r);
      g.addColorStop(0,"rgba(255,255,255,.55)");g.addColorStop(.6,`hsla(${b.h},80%,85%,.08)`);g.addColorStop(1,`hsla(${(b.h+60)%360},90%,80%,.35)`);
      ctx.beginPath();ctx.arc(b.x,b.y,b.r,0,6.283);ctx.fillStyle=g;ctx.fill();ctx.lineWidth=1;ctx.strokeStyle="rgba(255,255,255,.35)";ctx.stroke()}
    requestAnimationFrame(tick)};
  new IntersectionObserver(es=>{const was=run;run=es[0].isIntersecting;if(run&&!was)tick()}).observe(cv);
});

/* ---------- Explorador de vehículos ---------- */
const MHL=["Mantenimiento","Estándar","Intensiva","Exterior"],CL=["Interior básico","Intensivo","Exterior"];
const lv=(L,f)=>L.map((l,i)=>[l,!!f[i]]);
const V={
 auto:{cta:["Calcular mi precio","presupuesto.html"],z:{
  cab:["Cabina","Donde empieza cada viaje.",["Salpicadero, volante y mandos","Asientos y alfombrillas","Cristales por dentro","Rincones y portaobjetos"],lv(MHL,[1,1,1,0])],
  salon:["Salón y tapicerías","El corazón de la autocaravana.",["Aspirado de sofás y cojines","Mesa, armarios y superficies","Tapicerías a fondo y desmontaje de asientos (intensiva)","Ventanas por dentro"],lv(MHL,[1,1,1,0])],
  cocina:["Cocina","Grasa fuera, todo listo para cocinar.",["Fogones y encimera desengrasados","Fregadero y grifería","Armarios y superficies","Paredes y rincones"],lv(MHL,[1,1,1,0])],
  frigo:["Frigorífico","Limpio y sin olores.",["Interior, baldas y juntas","Limpieza normal incluida desde la estándar","Si está muy sucio: extra «frigorífico con exceso de suciedad»"],lv(MHL,[0,1,1,0])],
  bano:["Baño","Higiene de verdad, no solo a la vista.",["Inodoro, lavabo y plato de ducha","Mamparas y juntas","Espejos y armarios","Suelo y rincones"],lv(MHL,[1,1,1,0])],
  dormi:["Dormitorio","Para dormir como en casa.",["Colchón y bases aspirados","Armarios y altillos","Ventanas por dentro","Suelo y rincones"],lv(MHL,[1,1,1,0])],
  techo:["Techo y placas solares","Lo que no se ve, también.",["Techo lavado y secado","Placas solares y claraboyas (exterior intensivo)","Juntas y marcos (exterior intensivo)"],lv(MHL,[0,0,0,1])],
  carro:["Carrocería y llantas","Por fuera, impecable.",["Lavado a presión y secado","Llantas y pasos de rueda","Mosquitos y chorretones (intensivo)","Solo limpieza: no reparamos chapa ni pulimos"],lv(MHL,[0,0,0,1])],
  ozono:["Tratamiento de ozono","Adiós a olores y bacterias.",["Elimina olores de humedad, tabaco o mascotas","Llega a donde no llega el trapo","Incluido en la intensiva; en las demás, como extra"],lv(MHL,[0,0,1,0])]}},
 camper:{cta:["Calcular mi precio","presupuesto.html#v-cmed"],z:{
  cab:["Cabina","Asientos, salpicadero y cristales.",["Salpicadero, volante y mandos","Asientos delanteros (también giratorios)","Alfombrillas y cristales por dentro"],lv(MHL,[1,1,1,0])],
  cama:["Cama y asiento trasero","Donde se descansa.",["Aspirado de colchoneta y banco","Tapicerías a fondo (intensiva)","Huecos y rieles del asiento"],lv(MHL,[1,1,1,0])],
  mueble:["Mueble cocina","Pequeño pero completo.",["Fuego y fregadero","Armarios y cajones","Nevera: limpieza normal desde la estándar"],lv(MHL,[1,1,1,0])],
  techo:["Techo elevable","Por dentro y por fuera.",["Litera superior aspirada","Lona por fuera (exterior)","Juntas y marcos (exterior intensivo)"],lv(MHL,[1,1,1,1])],
  carro:["Carrocería y llantas","Por fuera, impecable.",["Lavado a presión y secado","Llantas y pasos de rueda","Mosquitos y chorretones (intensivo)","Solo limpieza: no reparamos chapa ni pulimos"],lv(MHL,[0,0,0,1])],
  ozono:["Tratamiento de ozono","Fuera olores en espacios pequeños.",["Ideal tras viajes con mascotas o humedad","Incluido en la intensiva; en las demás, como extra"],lv(MHL,[0,0,1,0])]}},
 caravana:{cta:["Calcular mi precio","presupuesto.html#v-carp"],z:{
  salon:["Salón","Sofás, mesa y armarios.",["Aspirado de sofás y cojines","Tapicerías a fondo (intensiva)","Ventanas por dentro"],lv(MHL,[1,1,1,0])],
  cocina:["Cocina","Desengrasada y lista.",["Fogones, encimera y fregadero","Armarios y superficies","Frigorífico: normal desde la estándar"],lv(MHL,[1,1,1,0])],
  bano:["Baño","Limpio y desinfectado.",["Inodoro, lavabo y ducha","Mamparas y juntas","Espejos y suelo"],lv(MHL,[1,1,1,0])],
  dormi:["Dormitorio","Descanso de verdad.",["Colchón aspirado","Armarios y altillos","Ventanas y rincones"],lv(MHL,[1,1,1,0])],
  techo:["Techo y claraboyas","Arriba también.",["Techo lavado y secado","Claraboyas y marcos (exterior intensivo)"],lv(MHL,[0,0,0,1])],
  carro:["Carrocería y llantas","Por fuera, impecable.",["Lavado a presión y secado","Llantas y pasos de rueda","Solo limpieza: no reparamos chapa ni pulimos"],lv(MHL,[0,0,0,1])],
  lanza:["Lanza y enganche","El detalle que nadie limpia.",["Lanza, cofre y rueda jockey","Sin desmontar piezas"],lv(MHL,[0,0,0,1])]}},
 coche:{cta:["Calcular precio del coche","presupuesto.html#coche"],z:{
  salpi:["Salpicadero y mandos","Todo lo que tocas a diario.",["Salpicadero, volante y consola","Rejillas y portaobjetos","Cristales por dentro"],lv(CL,[1,1,0])],
  asientos:["Asientos","Limpios de verdad.",["Aspirado a fondo","Tapicería completa o por asiento (extra)"],lv(CL,[1,1,0])],
  maletero:["Maletero","Profundo, si lo necesitas.",["Aspirado del maletero","Maletero profundo como extra"],lv(CL,[1,1,0])],
  pelos:["Pelos de mascota","El extra más pedido.",["Eliminación de pelos en asientos y moqueta","Se añade como extra"],[["Extra",true]]],
  cristales:["Cristales","Visión clara.",["Por dentro en el interior","Por fuera con el exterior"],lv(CL,[1,1,1])],
  carro:["Carrocería y llantas","Lavado a mano.",["Prelavado y lavado a mano","Llantas accesibles","Aclarado y secado","A domicilio sin recargo"],lv(CL,[0,0,1])]}},
 furgo:{cta:["Pedir presupuesto de flota","flotas.html"],z:{
  cab:["Cabina","Para quien la conduce cada día.",["Salpicadero, volante y asientos","Alfombrillas y cristales"],[["Precio a medida",true]]],
  carga:["Zona de carga","Limpia y ordenada.",["Barrido y limpieza de suelo y paredes","Sin olores (ozono si hace falta)"],[["Precio a medida",true]]],
  cristales:["Cristales","Por dentro y por fuera.",["Parabrisas y laterales"],[["Precio a medida",true]]],
  carro:["Exterior","Imagen de empresa.",["Lavado a mano y secado","Llantas","Solo limpieza: no reparamos chapa"],[["Precio a medida",true]]]}},
 camion:{cta:["Pedir presupuesto","cabezas-tractoras.html"],z:{
  salpi:["Salpicadero","El puesto de trabajo, impecable.",["Salpicadero, volante y mandos","Rejillas y portaobjetos"],[["Precio a medida",true]]],
  litera:["Litera","Descanso en ruta.",["Colchón aspirado","Huecos y armarios de la cabina"],[["Precio a medida",true]]],
  asientos:["Asientos","Tapicería y suelo.",["Aspirado a fondo","Tapicerías (según estado)","Alfombrillas"],[["Precio a medida",true]]],
  cristales:["Cristales","Visión clara.",["Parabrisas y laterales por dentro"],[["Precio a medida",true]]],
  carro:["Exterior de la cabina","Solo limpieza.",["Lavado exterior de la cabina","Llantas","No hacemos reparaciones ni pulidos"],[["Precio a medida",true]]]}}
};
const panel=$("#xpanel");
if(panel){
  let veh="auto",cur=null,auto=null,stopped=false;
  const dots=$("#xdots");
  const keys=()=>Object.keys(V[veh].z);
  const renderDots=()=>{dots.innerHTML=keys().map((k,i)=>`<button type="button" data-z="${k}">${i+1}. ${V[veh].z[k][0]}</button>`).join("")};
  const show=k=>{cur=k;const z=V[veh].z[k],n=keys().indexOf(k)+1,c=V[veh].cta;
    panel.innerHTML=`<div class="fade"><h3><span class="num">${n}</span>${z[0]}</h3><p style="margin:0;color:var(--soft)">${z[1]}</p><ul>${z[2].map(t=>`<li>${t}</li>`).join("")}</ul><p class="tiny" style="margin:0 0 6px;color:var(--soft)">Incluido en:</p><div class="x-lvls">${z[3].map(([l,ok])=>`<span class="x-lvl${ok?"":" no"}">${l}</span>`).join("")}</div><a class="btn b-gold" style="margin-top:18px" href="${c[1]}">${c[0]}</a></div>`;
    const st=$(`.x-veh[data-v="${veh}"]`);
    st.querySelectorAll(".x-hot,.x-zone").forEach(e=>e.classList.toggle("on",e.dataset.z===k));
    dots.querySelectorAll("button").forEach(e=>e.classList.toggle("on",e.dataset.z===k))};
  const stop=()=>{stopped=true;clearInterval(auto);auto=null};
  const setVeh=v=>{veh=v;$$(".x-vt").forEach(b=>b.classList.toggle("on",b.dataset.v===v));$$(".x-veh").forEach(s=>s.classList.toggle("on",s.dataset.v===v));renderDots();show(keys()[0])};
  $$(".x-vt").forEach(b=>b.addEventListener("click",()=>{stop();setVeh(b.dataset.v)}));
  $$(".x-veh").forEach(st=>st.querySelectorAll(".x-hot,.x-zone").forEach(e=>{
    e.addEventListener("click",()=>{stop();show(e.dataset.z)});
    e.addEventListener("keydown",ev=>{if(ev.key==="Enter"||ev.key===" "){ev.preventDefault();stop();show(e.dataset.z)}});
    if(fine)e.addEventListener("mouseenter",()=>{stop();show(e.dataset.z)})}));
  dots.addEventListener("click",e=>{const b=e.target.closest("button");if(b){stop();show(b.dataset.z)}});
  setVeh($(".x-veh").dataset.v);
  if(!calm){const io=new IntersectionObserver(es=>{if(es[0].isIntersecting&&!auto&&!stopped){auto=setInterval(()=>{const K=keys();show(K[(K.indexOf(cur)+1)%K.length])},3600)}else if(!es[0].isIntersecting&&auto){clearInterval(auto);auto=null}});io.observe(panel)}
  /* profundidad 3D del escenario */
  const stage=$(".x-stage");
  if(stage&&!calm){const set=(x,y)=>stage.style.transform=`rotateY(${x*10}deg) rotateX(${-y*7}deg)`;
    if(fine){const box=$(".x-van");box.addEventListener("pointermove",e=>{const r=box.getBoundingClientRect();set((e.clientX-r.left)/r.width-.5,(e.clientY-r.top)/r.height-.5)});box.addEventListener("pointerleave",()=>set(0,0))}
    else addEventListener("deviceorientation",e=>{if(e.gamma==null)return;set(Math.max(-.5,Math.min(.5,e.gamma/40)),Math.max(-.5,Math.min(.5,(e.beta-45)/40)))},{passive:true})}
}

/* ---------- Presupuesto en 4 pasos ---------- */
const sl=$$(".x-sl li"),sp=$$(".x-sp");
if(sl.length){
  let k=0,t=null,sub=null;
  const anim=n=>{clearInterval(sub);
    if(n===0){const f=$$(".x-vg figure");let i=0;f.forEach(x=>x.classList.remove("pick"));f[0].classList.add("pick");sub=setInterval(()=>{f.forEach(x=>x.classList.remove("pick"));i=(i+1)%f.length;f[i].classList.add("pick")},900)}
    if(n===2){const c=$$(".x-chipz span"),p=$$(".x-place span");[...c,...p].forEach(x=>x.classList.remove("on"));let i=0;sub=setInterval(()=>{if(i<2)c[i].classList.add("on");else if(i===2)p[0].classList.add("on");i++},700)}
    if(n===3){const el=$(".x-count"),to=+el.dataset.to,t0=performance.now();const f=now=>{const q=Math.min(1,(now-t0)/1200);el.textContent=Math.round(to*(1-Math.pow(1-q,3)));if(q<1&&k===3)requestAnimationFrame(f)};requestAnimationFrame(f)}};
  const go=n=>{k=n;sl.forEach(l=>{l.classList.toggle("on",+l.dataset.k===n);const b=l.querySelector(".bar");b.style.animation="none";b.offsetWidth;b.style.animation=""});sp.forEach(p=>p.classList.toggle("on",+p.dataset.k===n));if(!calm)anim(n);else{const el=$(".x-count");el.textContent=el.dataset.to}};
  const loop=()=>{clearInterval(t);if(!calm)t=setInterval(()=>go((k+1)%4),4000)};
  sl.forEach(l=>l.addEventListener("click",()=>{go(+l.dataset.k);loop()}));
  go(0);loop();
}

/* ---------- Escáner ---------- */
const chk=$$(".x-check li"),meter=$(".x-meter b");
if(chk.length&&meter){
  let i=0;const step=()=>{if(i===0)chk.forEach(c=>c.classList.remove("ok"));if(i<chk.length)chk[i].classList.add("ok");i=(i+1)%(chk.length+2);meter.style.width=Math.min(100,(Math.min(i,chk.length))/chk.length*100)+"%"};
  if(calm){chk.forEach(c=>c.classList.add("ok"));meter.style.width="100%"}else setInterval(step,900);
  const sp=$(".x-scanimg");if(sp&&!calm)for(let k=0;k<9;k++){const s=document.createElement("i");s.className="x-spark";s.style.left=(8+Math.random()*84)+"%";s.style.top=(8+Math.random()*84)+"%";s.style.animationDelay=(Math.random()*4.5)+"s";sp.appendChild(s)}
}

/* ---------- Móvil del área de clientes ---------- */
const tabs=$$(".x-tab"),scs=$$(".x-sc");
if(tabs.length){
  let k=0,t=null;
  const go=n=>{k=n;tabs.forEach(b=>b.classList.toggle("on",+b.dataset.s===n));scs.forEach(s=>s.classList.toggle("on",+s.dataset.s===n));tabs.forEach(b=>{const bar=b.querySelector(".bar");if(bar){bar.style.animation="none";bar.offsetWidth;bar.style.animation=""}})};
  const loop=()=>{clearInterval(t);if(!calm)t=setInterval(()=>go((k+1)%scs.length),5000)};
  tabs.forEach(b=>b.addEventListener("click",()=>{go(+b.dataset.s);loop()}));
  go(0);loop();
  const ph=$(".x-phone"),sec=$(".x-app");
  if(ph&&fine&&!calm){sec.addEventListener("pointermove",e=>{const r=sec.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;ph.style.transform=`rotateY(${x*24}deg) rotateX(${-y*14}deg)`});sec.addEventListener("pointerleave",()=>ph.style.transform="")}
}

/* ---------- Profundidad en tarjetas de todas las páginas ---------- */
if(fine&&!calm)$$(".lv,.levels article,.card,.bcard,.x-tilt").forEach(c=>{if(c.closest(".x-c3"))return;c.classList.add("x-tilt");
  c.addEventListener("pointermove",e=>{const r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.transform=`perspective(900px) rotateY(${x*8}deg) rotateX(${-y*8}deg) translateY(-4px)`});
  c.addEventListener("pointerleave",()=>c.style.transform="")});

/* ---------- Guía de pasos en la calculadora ---------- */
const calcF=$("#calc"),cfg=$("#cfg");
if(calcF&&cfg){
  const ST=[["🚐","Vehículo","Elige tu vehículo y su tamaño: cuanto más grande, más horas de trabajo."],["✨","Limpieza","Elige el nivel: mantenimiento, estándar o intensiva. El precio cambia al momento."],["🧴","Extras y lugar","Añade ozono, tapicerías o extras, y dinos dónde lo hacemos."],["📩","Tus datos","Déjanos tus datos y envíalo: te llega al correo y a tu área."]];
  const G=document.createElement("div");G.className="x-guide";G.innerHTML=ST.map((s,i)=>`<button type="button" data-g="${i}"><i>${s[0]}</i>${s[1]}</button>`).join("")+'<p class="x-gtip"></p>';
  calcF.parentNode.insertBefore(G,calcF);
  const of=h=>{const t=h.textContent.toLowerCase();if(/veh|tamaño|gama|bono|antig/.test(t))return 0;if(/limpieza interior|servicio|cómo está|exterior/.test(t))return 1;return 2};
  let cur=-1;
  const mark=n=>{if(n===cur)return;cur=n;G.querySelectorAll("button").forEach((b,i)=>{b.classList.toggle("on",i===n);b.classList.toggle("ok",i<n)});G.querySelector(".x-gtip").textContent=ST[n][2]};
  const shown=e=>e&&e.offsetParent!==null;
  const targets=()=>[...cfg.querySelectorAll(".qh")].map(h=>[h,of(h)]).concat([[shown($("#fdata"))?$("#fdata"):shown($("#bonoCta"))?$("#bonoCta"):$("#sendBtn"),3]]).filter(x=>shown(x[0]));
  const upd=()=>{let n=0;const y=innerHeight*.45;for(const [el,k] of targets()){if(el.getBoundingClientRect().top<y)n=k}mark(n)};
  addEventListener("scroll",upd,{passive:true});new MutationObserver(upd).observe(cfg,{childList:true,subtree:true});upd();
  G.addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;const k=+b.dataset.g;const t=targets().find(x=>x[1]===k);if(t)scrollTo({top:t[0].getBoundingClientRect().top+scrollY-170,behavior:calm?"auto":"smooth"})});
}

/* ---------- Tarjeta regalo en 3D con brillo ---------- */
const gc=$(".gcard");
if(gc&&!calm){gc.classList.add("x-gc");const sh=document.createElement("i");sh.className="x-gshine";gc.appendChild(sh);
  const set=(x,y)=>{gc.style.transform=`perspective(900px) rotateY(${x*22}deg) rotateX(${-y*16}deg)`;gc.style.setProperty("--gx",(x+.5)*100+"%");gc.style.setProperty("--gy",(y+.5)*100+"%")};
  if(fine){gc.addEventListener("pointermove",e=>{const r=gc.getBoundingClientRect();set((e.clientX-r.left)/r.width-.5,(e.clientY-r.top)/r.height-.5)});gc.addEventListener("pointerleave",()=>set(0,0))}
  else addEventListener("deviceorientation",e=>{if(e.gamma!=null)set(Math.max(-.5,Math.min(.5,e.gamma/40)),Math.max(-.5,Math.min(.5,(e.beta-45)/40)))},{passive:true});
  set(0,0)}

/* ---------- Tarjetas 3D ---------- */
if(fine&&!calm)$$(".x-c3").forEach(c=>{
  c.addEventListener("pointermove",e=>{const r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height;c.style.transform=`rotateY(${(x-.5)*18}deg) rotateX(${(.5-y)*14}deg) translateZ(10px)`;c.style.setProperty("--mx",x*100+"%");c.style.setProperty("--my",y*100+"%")});
  c.addEventListener("pointerleave",()=>c.style.transform="")});
})();

/* ---------- Vídeo de portada: solo si la conexión lo permite ---------- */
(()=>{const vd=document.querySelector("video.x-hvid[data-auto]");if(!vd)return;
  const c=navigator.connection||{};const slow=c.saveData||/2g/.test(c.effectiveType||"");
  if(matchMedia("(prefers-reduced-motion: reduce)").matches||slow)return;
  const go=()=>{vd.preload="auto";const p=vd.play();if(p&&p.catch)p.catch(()=>{})};
  if(document.readyState==="complete")setTimeout(go,300);else addEventListener("load",()=>setTimeout(go,300),{once:true});
})();

/* ---------- Área de empresa (muestra) ---------- */
(()=>{const P=document.querySelector(".x-portal");if(!P)return;
  const tabs=[...P.querySelectorAll(".x-pt")],panes=[...P.querySelectorAll(".x-pp")];let i=0,t=null;
  const calm=matchMedia("(prefers-reduced-motion: reduce)").matches;
  const show=k=>{i=k;tabs.forEach((b,j)=>{b.classList.toggle("on",j===k);b.setAttribute("aria-selected",j===k)});
    const id=tabs[k].dataset.p;panes.forEach(p=>p.classList.toggle("on",p.dataset.p===id))};
  const loop=()=>{clearInterval(t);if(!calm&&!P.classList.contains("hold"))t=setInterval(()=>show((i+1)%tabs.length),6000)};
  tabs.forEach((b,k)=>b.addEventListener("click",()=>{P.classList.add("hold");clearInterval(t);show(k)}));
  if("IntersectionObserver"in window){new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)loop();else clearInterval(t)}),{threshold:.3}).observe(P)}else loop();
})();

/* ---------- Enlace directo a una pestaña del explorador (p. ej. #caravana) ---------- */
(()=>{const v=location.hash.slice(1);if(!/^[a-z]+$/.test(v))return;const b=document.querySelector(`.x-vt[data-v="${v}"]`);if(!b)return;
  setTimeout(()=>{b.click();const s=document.getElementById("explora");if(s)s.scrollIntoView({block:"start"})},50)})();

/* ---------- Aurora: solo icono al bajar ---------- */
(()=>{const a=document.querySelector(".brisa");if(!a)return;const f=()=>a.classList.toggle("mini",scrollY>250);addEventListener("scroll",f,{passive:true});f()})();

/* ---------- Tablas de precios: si no caben a lo ancho, se ven como tarjetas (sin desplazarse de lado) ---------- */
(()=>{const lab=()=>document.querySelectorAll(".scroll table").forEach(t=>{const th=[...t.querySelectorAll("thead th")].map(x=>x.textContent.trim());if(th.length<3)return;
  t.querySelectorAll("tbody tr").forEach(r=>[...r.children].forEach((c,i)=>c.setAttribute("data-label",th[i]||"")));
  t.classList.remove("x-tc-on");const w=t.parentElement.clientWidth;if(t.scrollWidth>w+1)t.classList.add("x-tc-on")});
  let q;const later=()=>{clearTimeout(q);q=setTimeout(lab,120)};
  lab();addEventListener("load",lab);addEventListener("resize",later);const tf=document.getElementById("tarifas");if(tf)new MutationObserver(later).observe(tf,{childList:true});})();
