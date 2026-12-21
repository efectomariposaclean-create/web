{
/* ====== DATOS · Tarifario Maestro V3 (24/11/2026) · particulares · IVA incluido ====== */
const WA="34614065526";               /* WhatsApp de empresa */
const ENDPOINT="https://script.google.com/macros/s/AKfycbzb4B2dMf78rWdDn36t24zz6hom2zQ-DDWfm9C6VYg2fyRheX7sB7MU0ZEKAVQVJSX9/exec"; /* servidor de EM Operaciones */
const AREA="https://efectomariposaclean-create.github.io/em-operaciones/cliente.html";
const TOWNS=["San Martín de la Vega","Madrid capital","Valdemoro","Pinto","Ciempozuelos","Getafe","Parla","Aranjuez","Rivas-Vaciamadrid","Arganda del Rey","Alcalá de Henares","Torrejón de Ardoz","Las Rozas","Majadahonda","Pozuelo de Alarcón","Boadilla del Monte","Villaviciosa de Odón","Móstoles","Alcorcón","Alcobendas","San Sebastián de los Reyes","Torrelodones","Collado Villalba"];
const $=id=>document.getElementById(id);
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const eur=(n,d)=>n.toLocaleString("es-ES",{minimumFractionDigits:d?2:0,maximumFractionDigits:d?2:0,useGrouping:"always"})+" €";
const eur2=n=>eur(Math.round(n*100)/100,Math.round(n*100)%100!==0);
const reduce=matchMedia("(prefers-reduced-motion: reduce)").matches;
const waLink=m=>"https://wa.me/"+WA+(m?"?text="+encodeURIComponent(m):"");
document.querySelectorAll("[data-wa]").forEach(a=>a.href=waLink(a.dataset.wa||""));

/* procedencia: ?origen=QR-K2 en el enlace (se recuerda 30 días); si no, se deduce de dónde viene */
/* Almacenamiento: solo se guarda 30 días si la persona lo acepta; si no, dura lo que la pestaña */
const CK=(()=>{try{return localStorage.getItem("emw:ck")}catch(e){return null}})();
const STO=()=>{try{return CK==="si"?localStorage:sessionStorage}catch(e){return null}};
const LSg=(k,d)=>{try{const v=STO().getItem("emw:"+k);return v==null?d:JSON.parse(v)}catch(e){return d}},LSs=(k,v)=>{try{STO().setItem("emw:"+k,JSON.stringify(v))}catch(e){}};
const ORIGEN=(()=>{let o=null;try{o=new URLSearchParams(location.search).get("origen")}catch(e){}
 o=o&&o.toUpperCase().replace(/[^A-Z0-9_-]/g,"").slice(0,40);const prev=LSg("origen",null),now=Date.now();
 if(o){LSs("origen",{v:o,t:now});return o}if(prev&&now-prev.t<30*864e5)return prev.v;
 const r=document.referrer||"";const v=/google\./.test(r)?"GOOGLE":/instagram\./.test(r)?"INSTAGRAM":/tiktok\./.test(r)?"TIKTOK":/facebook\.|fb\./.test(r)?"FACEBOOK":/whatsapp/.test(r)?"WHATSAPP":"WEB";
 LSs("origen",{v,t:now});return v})();
const device=LSg("device")||(()=>{const d="w"+Math.random().toString(36).slice(2)+Date.now().toString(36);LSs("device",d);return d})();
document.querySelectorAll("[data-area]").forEach(a=>{if(!/^https?:/.test(a.href))return;const u=new URL(a.href);u.searchParams.set("origen",ORIGEN);a.href=u.toString()});
document.querySelectorAll("select.conocio").forEach(s=>s.addEventListener("change",()=>{const c=s.parentElement.querySelector(".colab");c.classList.toggle("hide",!/Colaborador|Recomendación/.test(s.value))}));
const proc=p=>({origen:ORIGEN,conocio:$(p+"conocio").value,colaborador:$(p+"colab").value.trim(),pagina:location.pathname.split("/").pop().replace(".html","")||"inicio",device});
/* envío al servidor de EM Operaciones (acción pRequest): crea la solicitud, el prospecto y los correos */
async function postForm(data,action){
 if(data.web_trap)return{ok:true,t:"",numero:"—"};
 try{const r=await fetch(ENDPOINT,{method:"POST",headers:{"Content-Type":"text/plain;charset=utf-8"},body:JSON.stringify({action:action||"pRequest",data})});const j=await r.json();return j.ok?Object.assign({ok:true},j.data):{ok:false,error:j.error||"No se pudo enviar."}}
 catch(e){return{ok:false,error:"No hemos podido enviarlo ahora mismo. Inténtalo de nuevo o escríbenos por WhatsApp al 614 065 526."}}
}
const areaLink=t=>AREA+"?origen="+encodeURIComponent(ORIGEN)+"#s="+encodeURIComponent(t);
/* menú móvil */
const mb=$("menuBtn"),ln=$("links");
if(mb&&ln)mb.addEventListener("click",()=>{const o=ln.classList.toggle("open");mb.setAttribute("aria-expanded",o)});

/* aparición suave */
const io=new IntersectionObserver(es=>es.forEach(en=>{if(en.isIntersecting){en.target.classList.add("in");io.unobserve(en.target)}}),{threshold:.1});
document.querySelectorAll(".rv").forEach(el=>io.observe(el));


/* ====== RECOMENDADOR ====== */
const qz=$("quiz");
if(qz){const ans={};const steps=[...qz.querySelectorAll(".qstep")];const bar=$("qbar");
 const show=i=>{steps.forEach((s,j)=>s.classList.toggle("on",j===i));if(bar)bar.innerHTML=steps.slice(0,-1).map((_,j)=>`<i class="${j<=i?"on":""}"></i>`).join("")};
 qz.addEventListener("click",e=>{const b=e.target.closest("button[data-q]");if(b){ans[b.dataset.q]=b.dataset.v;const i=steps.indexOf(b.closest(".qstep"));if(i<steps.length-2)show(i+1);else{result();show(steps.length-1)}}
  if(e.target.closest("[data-restart]")){show(0)}});
 function result(){const deep=ans.ultima==="mucho"||ans.extra==="si";const gama=deep?"intensiva":"estandar";
  const plan={una:null,poco:"escapadas",fines:"temporadas",mucho:"siempre"}[ans.uso];const PL={escapadas:{n:"Escapadas",f:"antes de la temporada y al guardarla"},temporadas:{n:"Temporadas",f:"una por estación"},siempre:{n:"Siempre a punto",f:"cada dos meses, combinando a fondo y mantenimiento"}};
  const lvl=deep?"Intensivo":"Estándar";
  const ozono=ans.extra==="si";
  let h=`<p class="kick">Nuestra recomendación</p><div><span class="pill">${plan?"Bono "+PL[plan].n:"Limpieza suelta"}</span><span class="pill">${plan?"Gama "+(deep?"intensiva":"estándar"):"Nivel "+lvl}</span>${ozono?'<span class="pill">+ Ozono</span>':""}</div>`;
  h+=`<p class="lead" style="margin-top:12px">${deep?"Como hace tiempo de la última limpieza a fondo, o hay mascotas, manchas u olores, te conviene empezar por una limpieza intensiva: incluye tapicerías y ozono.":"Tu vehículo está cuidado: con la limpieza estándar queda impecable por dentro, y si quieres sumamos el exterior en la misma visita."} ${plan?PL[plan].n+": "+PL[plan].f+".":"Si más adelante la usas a menudo, un bono te sale más a cuenta."}</p>`;
  const hash=plan?`bono-${plan}-${gama}`:`suelta-${deep?"int":"est"}${ozono?"-ozono":""}`;
  $("qout").innerHTML=h;$("qgo").href="presupuesto.html#"+hash;
  if($("calc")){$("qgo").addEventListener("click",e=>{e.preventDefault();location.hash=hash;applyHash();$("calc").scrollIntoView({behavior:reduce?"auto":"smooth"})},{once:true})}
 }
 show(0);
}

/* ====== PRESUPUESTO · mismo cálculo y mismas opciones que el área de clientes (EM Operaciones 4.2) ====== */
const RATES=[[149,199,349,49,89],[159,219,379,59,109],[179,249,429,69,129],[169,229,399,69,129],[189,269,449,89,159],[189,269,449,89,159],[209,289,479,99,179],[219,309,509,109,189]];
const NAMES=["Mini camper","Camper mediana","Gran camper","Caravana pequeña","Caravana grande","Autocaravana perfilada","Autocaravana capuchina","Autocaravana integral"];
const VFOT=["mini-camper","camper-mediana","gran-camper","caravana-pequena","caravana-grande","perfilada","capuchina","integral"],CFOT=["coche-pequeno","coche-mediano","suv"];
const VIMG=i=>"img/veh/"+(VFOT[i]||"perfilada")+".webp",CIMG=i=>"img/veh/"+(CFOT[i]||"coche-mediano")+".webp";
const CARS=[["Turismo pequeño",[42.35,72.60,90.75,121.00]],["Turismo mediano",[54.45,90.75,108.90,145.20]],["Turismo grande / SUV",[66.55,108.90,133.10,175.45]]];
const CSRV=[["Interior básico","Aspirado, salpicadero, plásticos interiores y cristales"],["Interior + exterior básico","Lo anterior y lavado exterior a presión con secado"],["Interior intensivo","Interior a fondo con detalle: movemos y abatimos asientos (sin desmontarlos)"],["Intensivo + exterior básico","Interior intensivo y lavado exterior"]];
const CEXT=[["tap","Tapicería completa",96.80],["mal","Maletero profundo",24.20],["pel","Eliminación de pelos",30.25]];
const XT=[["oz","Ozono","Elimina olores (tabaco, humedad, mascotas) y desinfecta. Ya va incluido en la intensiva.",49],["pl","Recuperación e hidratación de plásticos","Devuelve el color a los plásticos exteriores castigados por el sol.",59],["fr","Frigorífico con exceso de suciedad","Solo si hay grasa acumulada, el congelador huele mal o la nevera se puede desmontar (caravanas). La limpieza normal ya va incluida.",24.20]];
const OTHER=["Furgoneta","Cabeza tractora","Camión","Autobús"];
const OIMG={"Furgoneta":"furgoneta","Cabeza tractora":"cabeza-tractora","Camión":"camion","Autobús":"autobus","Flota de empresa":"flota"},OI=n=>"img/veh/"+(OIMG[n]||"furgoneta")+".webp";
const VC=(k,val,img,label,on,cls)=>`<button type="button" class="vcard${cls?" "+cls:""}${on?" on":""}" data-k="${k}" data-val='${JSON.stringify(val)}'><img src="${img}" alt="" loading="lazy"><span>${label}</span></button>`;
const MIN_BIEN=150;
// Campings colaboradores: solo para sus clientes; recepción confirma con la parcela o la reserva.
const CAMP_WEB=true;   // se enciende cuando el servidor de la app acepte el camping desde la web
const CAMPS=[["CAPFUN","Camping El Escorial · CapFun"]];
const BONOS={Escapadas:7,Temporadas:10,"Siempre a punto":12};
const BDESC={Escapadas:"Antes de la temporada y al guardarla",Temporadas:"Una por estación · el más elegido","Siempre a punto":"Cada dos meses, combinando a fondo y mantenimiento"};
const BCOMPO={estandar:{Escapadas:[[1,2]],Temporadas:[[1,4]],"Siempre a punto":[[1,2],[0,4]]},intensiva:{Escapadas:[[2,2]],Temporadas:[[2,2],[1,2]],"Siempre a punto":[[2,2],[0,4]]}};
const BCOMPO_C={estandar:{Escapadas:[[1,2]],Temporadas:[[1,4]],"Siempre a punto":[[1,2],[0,4]]},intensiva:{Escapadas:[[3,2]],Temporadas:[[3,2],[1,2]],"Siempre a punto":[[3,2],[0,4]]}};
const BSRV=["Mantenimiento de interior","Limpieza estándar de interior","Limpieza intensiva de interior"];
const EXTN=v=>`El exterior no va incluido: si lo quieres, se añade en cada visita por ${eur(RATES[v][3])} (exterior básico).`;
const R2=n=>Math.round(n*100)/100;   /* mismo redondeo que el servidor */
function bonoCalc(v,a,base,bono){const r=RATES[v];let bruto=0;const comp=BCOMPO[base][bono].map(c=>{const u=R2(r[c[0]]*(c[0]?1+a/100:1));bruto+=u*c[1];return{n:c[1],srv:BSRV[c[0]],unit:u}});bruto=R2(bruto);const total=R2(bruto*(1-BONOS[bono]/100));return{comp,visitas:comp.reduce((t,c)=>t+c.n,0),bruto,pct:BONOS[bono],total,primero:R2(total/2)}}
function bonoCalcC(cv,base,bono){const car=CARS[cv][1];let bruto=0;const comp=BCOMPO_C[base][bono].map(c=>{bruto+=car[c[0]]*c[1];return{n:c[1],srv:CSRV[c[0]][0],unit:car[c[0]]}});bruto=R2(bruto);const total=R2(bruto*(1-BONOS[bono]/100));return{comp,visitas:comp.reduce((t,c)=>t+c.n,0),bruto,pct:BONOS[bono],total,primero:R2(total/2)}}
const compoTxt=c=>c.map(x=>x.n+" × "+x.srv.toLowerCase()).join(" + ");
/* líneas como en el servidor (precio_) */
function lineas(q){const L=[],add=(c,imp)=>{if(imp)L.push([c,R2(imp)])};
 if(q.tipo==="coche"){const car=CARS[q.cv],tap=q.cx.indexOf("tap")>=0;add(CSRV[q.cs][0]+" · "+car[0],car[1][q.cs]);if(q.seats&&!tap)add(q.seats+" × asiento textil",q.seats*24.20);CEXT.forEach(x=>{if(q.cx.indexOf(x[0])>=0)add(x[1],x[2])});return L}
 const r=RATES[q.v],srv=q.s,inten=srv===2;
 add(["Mantenimiento","Interior estándar","Interior intensivo"][srv]+" · "+NAMES[q.v],r[srv]);
 if(srv&&q.a)add("Antigüedad (+"+q.a+" %)",r[srv]*q.a/100);
 if(q.ex)add("Exterior "+(q.ex===1?"básico":"intensivo"),r[q.ex+2]);
 if(!inten)add({39:"Tapicería: un asiento",69:"Tapicería: asientos de cabina",129:"Tapicería: cuatro plazas"}[q.seat]||"",q.seat);
 add({69:"Colchón individual",99:"Colchón doble"}[q.bed]||"",q.bed);
 if(inten)L.push(["Ozono (incluido en la intensiva)",0]);
 XT.forEach(x=>{if(q.xt.indexOf(x[0])<0||(x[0]==="oz"&&inten))return;add(x[1],x[3])});
 if(q.w===1)add("A domicilio (+10 %)",L.reduce((t,l)=>t+l[1],0)*0.1);
 return L}
function calcQ(q){const L=lineas(q),bruto=R2(L.reduce((t,l)=>t+l[1],0)),pct=0,desc=R2(bruto*pct/100),bien=bruto>=MIN_BIEN;return{L,bruto,pct,desc,total:R2(bruto-desc),conCuenta:bien?R2(bruto*0.9):0}}
function selOf(q){if(q.tipo==="coche")return{tipo:"coche",v:q.cv,s:q.cs,seats:q.cx.indexOf("tap")>=0?0:q.seats,ex:q.cx.slice(),w:q.w,rec:q.w===2&&q.rec,sm:false,enSM:q.w!==3&&q.sm,...(q.w===3?{parc:String(q.parc||"").trim(),campOk:!!q.campOk}:{})};
 return{tipo:"auto",v:q.v,a:q.a,st:q.st,s:q.s,ex:q.ex,seat:q.s===2?0:q.seat,bed:q.bed,xt:q.xt.filter(k=>!(q.s===2&&k==="oz")),w:q.w,rec:q.w===2&&q.rec,sm:false,enSM:q.w!==3&&q.sm,...(q.w===3?{parc:String(q.parc||"").trim(),campOk:!!q.campOk}:{})}}

const cf=$("calc");let applyHash=()=>{};
if(cf){
 const q={tipo:"auto",v:5,a:0,st:0,s:1,ex:0,seat:0,bed:0,xt:[],w:2,rec:false,sm:false,parc:"",campOk:false,cv:1,cs:1,seats:0,cx:[]};
 const B={tipo:"auto",v:5,cv:1,a:0,base:"estandar",bono:"Temporadas"};
 let mode="auto",shown=0,anim,msg="",otro=OTHER[0];
 const chip=(k,val,label,price,on,dis)=>`<button type="button" class="chip2${on?" on":""}" data-k="${k}" data-val='${JSON.stringify(val)}'${dis?" disabled":""}>${esc(label)}${price?`<i>${esc(price)}</i>`:""}</button>`;
 const opt=(k,val,title,sub,price,on,dis,check)=>`<button type="button" class="opt2${on?" on":""}${check?" chk":""}" data-k="${k}" data-val='${JSON.stringify(val)}'${dis?" disabled":""}><span class="dot">${check&&on?"✓":""}</span><span class="t"><b>${esc(title)}</b><span>${esc(sub)}</span></span><span class="p">${esc(price||"")}</span></button>`;
 const TX={man:"Repaso de todo el interior entre limpiezas, con el vehículo en buen estado y un máximo de 60 días desde la última. Para clientes habituales.",std:"Salón, cocina, baño, dormitorio, suelos y cristales por dentro, y frigorífico. Unas 4 h de trabajo: la limpieza completa que necesita la mayoría.",int:"Una jornada (7–8 h): todo lo del estándar más a fondo, con tapicerías por inyección-extracción, ozono y desmontaje de asientos cuando es seguro. Para vehículos parados meses, con humedad u olores, o antes de venderlos.",exi:"Exterior básico (unas 1 h): lavado a presión de carrocería, cristales y llantas, y secado completo, techo incluido. Exterior intensivo (2–3 h): lo del básico con detalle: mosquitos del frontal, chorretones negros, juntas, marcos de ventanas y puertas y placas solares, cuidando siliconas y cierres. Siempre limpieza, no reparación."};
 const QI=t=>`<details class="qi"><summary>¿Qué incluye?</summary><p>${esc(t)}</p></details>`;
 const H=(t,s)=>`<h3 class="qh">${t}${s?`<small>${s}</small>`:""}</h3>`;
 function drawCfg(){let h="";
  if(mode==="auto"){const r=RATES[q.v],inten=q.s===2;
   h+=H("Tu vehículo")+`<div class="vcards">`+NAMES.map((n,i)=>`<button type="button" class="vcard${q.v===i?" on":""}" data-k="v" data-val="${i}"><img src="${VIMG(i)}" alt="" loading="lazy"><span>${n.replace("Autocaravana ","Autocaravana<br>")}</span></button>`).join("")+`</div>`;
   h+=H("Antigüedad")+`<div class="chips2">`+[[0,"Hasta 5 años"],[10,"De 5 a 10"],[25,"Más de 10"]].map(x=>chip("a",x[0],x[1],x[0]?"+"+x[0]+" %":"",q.a===x[0])).join("")+`</div>`;
   h+=H("¿Cómo está por dentro?","Sé sincero: lo comprobamos con tus fotos y así no hay sorpresas.")+`<div class="chips2">`+["Habitual","Suciedad acumulada","Recuperación"].map((n,i)=>chip("st",i,n,"",q.st===i)).join("")+`</div>`;
   const aj=x=>R2(x*(1+q.a/100)),pStd=aj(r[1]),pInt=aj(r[2]),sep=R2(pStd+129+49),dif=R2(pInt-sep),car=q.v===3||q.v===4;
   const vline=`Por separado: estándar + tapicería + ozono = ${eur2(sep)}. `+(dif>0?`El intensivo, por solo ${eur2(dif)} más: todo a fondo durante una jornada completa y desmontaje de asientos incluido.`:`Con el intensivo te ahorras ${eur2(-dif)} y lo tienes todo a fondo, con desmontaje de asientos incluido.`);
   h+=H("Limpieza interior","El precio depende del tamaño del vehículo.")+
    opt("s",1,"Estándar · ★ El más pedido · unas 4 h","Salón, cocina, baño, dormitorio, suelos y cristales por dentro, y frigorífico.",eur2(pStd),q.s===1)+QI(TX.std)+
    opt("s",2,"Intensivo · Puesta a punto · 7–8 h","Todo lo del estándar más a fondo, con tapicerías, ozono y desmontaje de asientos.",eur2(pInt),q.s===2)+`<p class="vline">💡 ${esc(vline)}</p>`+QI(TX.int+(car?" En caravanas, se desmonta lo que se puede mover.":""))+
    opt("s",0,"Mantenimiento · para clientes habituales","Desde tu área de clientes, tras tu primera limpieza (máx. 60 días desde la última).",eur2(r[0]),false,true)+QI(TX.man);
   h+=H("Exterior","Se añade a tu limpieza interior.")+opt("ex",0,"Sin exterior","Solo interior","",q.ex===0)+
    opt("ex",1,"Exterior básico · unas 1 h","Lavado a presión de carrocería, cristales y llantas, y secado completo, techo incluido.",eur2(r[3]),q.ex===1)+
    opt("ex",2,"Exterior intensivo · 2–3 h","Lo del básico con detalle: mosquitos, chorretones, juntas, marcos y placas solares.",eur2(r[4]),q.ex===2)+QI(TX.exi);
   h+=H("Tapicerías",inten?"Incluidas en la intensiva":"")+(inten?"":`<div class="chips2">`+[[0,"Ninguna"],[39,"Un asiento"],[69,"Asientos de cabina"],[129,"Cuatro plazas"]].map(x=>chip("seat",x[0],x[1],x[0]?eur2(x[0]):"",q.seat===x[0])).join("")+`</div>`);
   h+=H("Colchones")+`<div class="chips2">`+[[0,"Ninguno"],[69,"Individual"],[99,"Doble"]].map(x=>chip("bed",x[0],x[1],x[0]?eur2(x[0]):"",q.bed===x[0])).join("")+`</div>`;
   h+=H("Extras","Solo si los necesitas. Cada uno te dice cuándo tiene sentido.")+XT.map(x=>{const inc=inten&&x[0]==="oz",on=q.xt.indexOf(x[0])>=0||inc;return opt("xt",x[0],x[1],x[0]==="pl"&&q.a===25?x[2]+" Tu vehículo tiene más de 10 años: lo valoramos con tus fotos y, si no se puede recuperar, no te lo cobramos.":x[2],inc?"Incluido":eur2(x[3]),on,inc,true)}).join("");
  }else if(mode==="coche"){const car=CARS[q.cv],tap=q.cx.indexOf("tap")>=0;
   h+=H("Tamaño del coche")+`<div class="vcards v3">`+CARS.map((c,i)=>VC("cv",i,CIMG(i),c[0],q.cv===i)).join("")+`</div>`;
   h+=H("Servicio")+CSRV.map((x,i)=>opt("cs",i,x[0],x[1],eur2(car[1][i]),q.cs===i)).join("");
   h+=H("Asientos textiles",tap?"Incluidos en la tapicería completa":"24,20 € por asiento")+(tap?"":`<div class="chips2">`+[0,1,2,3,4,5].map(n=>chip("seats",n,n?n+(n>1?" asientos":" asiento"):"Ninguno","",q.seats===n)).join("")+`</div>`);
   h+=H("Extras")+`<div class="chips2">`+CEXT.map(x=>chip("cx",x[0],(q.cx.indexOf(x[0])>=0?"✓ ":"+ ")+x[1],eur2(x[2]),q.cx.indexOf(x[0])>=0)).join("")+`</div>`;
  }else if(mode==="otros"){
   h+=H("¿Qué vehículo?","Para estos vehículos preparamos un precio a medida: déjanos tus datos y te llamamos.")+`<div class="vcards v5">`+OTHER.concat("Flota de empresa").map(n=>VC("otro",n,OI(n),n+"<small>A consultar</small>",otro===n,n==="Flota de empresa"?"vfl":"")).join("")+`</div>`;
  }else{
   const auto=B.tipo!=="coche";
   h+=H("Tu vehículo")+`<div class="chips2">`+chip("btipo","auto","Autocaravana · camper · caravana","",auto)+chip("btipo","coche","Coche","",!auto)+`</div>`;
   h+=auto?`<div class="vcards" style="margin-top:8px">`+NAMES.map((n,i)=>VC("bv",i,VIMG(i),n.replace("Autocaravana ","Autocaravana<br>"),B.v===i)).join("")+`</div>`+H("Antigüedad")+`<div class="chips2">`+[[0,"Hasta 5 años"],[10,"De 5 a 10"],[25,"Más de 10"]].map(x=>chip("ba",x[0],x[1],x[0]?"+"+x[0]+" %":"",B.a===x[0])).join("")+`</div>`
    :`<div class="vcards v3" style="margin-top:8px">`+CARS.map((c,i)=>VC("bcv",i,CIMG(i),c[0],B.cv===i)).join("")+`</div>`;
   h+=H("Gama","Estándar si está cuidada; intensiva si hace tiempo que no se limpia a fondo, hay manchas o viajan mascotas.")+opt("bbase","estandar","Gama estándar","Limpiezas estándar"+(auto?"":" (interior + exterior básico)"),"",B.base==="estandar")+opt("bbase","intensiva","Gama intensiva","Empieza con limpiezas intensivas","",B.base==="intensiva");
   h+=H("Tu bono","Vigencia 12 meses · pagas el 50 % al contratar y el resto en cada visita")+Object.keys(BONOS).map(k=>{const c=auto?bonoCalc(B.v,B.a,B.base,k):bonoCalcC(B.cv,B.base,k);return opt("bono",k,k+" · "+c.visitas+" visitas · −"+c.pct+" %",BDESC[k]+" · "+compoTxt(c.comp),eur2(c.total),B.bono===k)}).join("");
  }
  if(mode==="auto"||mode==="coche"){
   const WN={2:"En nuestra base · San Martín de la Vega",0:"Recinto de Alcalá de Henares",1:mode==="auto"?"A domicilio (+10 %)":"A domicilio",3:"Camping El Escorial · clientes"};
   if(q.w===3&&!CAMP_WEB)q.w=2;
   const ws=[2,0,1].concat(CAMP_WEB?[3]:[]);
   h+=H("¿Dónde lo hacemos?")+`<label class="wlab">Ubicación<select id="wsel" class="wsel2">`+ws.map(k=>`<option value="${k}"${q.w===k?" selected":""}>${esc(WN[k])}</option>`).join("")+`</select></label>`;
   if(q.w===2)h+=`<p class="wnote">Con agua y luz a mano. ¿Lo traes tú o te lo recogemos? (a 10-15 min: Valdemoro, Pinto, Ciempozuelos…)</p><div class="chips2">`+chip("rec",false,"Lo llevo yo","",!q.rec)+chip("rec",true,"Recogedlo vosotros","Gratis",q.rec)+`</div>`;
   if(q.w===0)h+=`<p class="wnote">Nos vemos en el recinto el día acordado.</p>`;
   if(q.w===1)h+=`<p class="wnote">Casa, parcela o nave. Si no hay agua o luz, llevamos generador y depósito.${mode==="auto"?" Suma un 10 % por el desplazamiento y el montaje.":" Sin recargo."}</p>`;
   if(q.w===3)h+=`<div class="wcamp"><p class="wnote">Interior en tu parcela y exterior en el lavadero del camping, sin recargo. <b>Solo para clientes alojados en el camping:</b> la recepción confirmará tu reserva antes de que puedas reservar día, y lleva el control de quién de nuestro equipo entra y sale.</p><label class="f">Nº de parcela o de reserva<input id="parc" maxlength="40" placeholder="Ej.: P-23 o nº de reserva" value="${esc(q.parc||"")}"></label><label class="ck"><input type="checkbox" id="campok"${q.campOk?" checked":""}> <span>Acepto que pasemos mi nombre y primer apellido, mi parcela, el tipo de vehículo y la fecha a la recepción del camping para confirmar que soy cliente.</span></label></div>`;
   if(q.w!==3)h+=`<div class="chips2" style="margin-top:8px">`+chip("sm",!q.sm,(q.sm?"✓ ":"+ ")+"Mi vehículo está en San Martín de la Vega","",q.sm)+`</div>`;
  }
  $("cfg").innerHTML=h;
  $("fdata").classList.toggle("hide",mode==="bono");$("bonoCta").classList.toggle("hide",mode!=="bono");
  document.querySelectorAll(".only-quote").forEach(e=>e.classList.toggle("hide",mode==="otros"||mode==="bono"));
  document.querySelectorAll(".only-otros").forEach(e=>e.classList.toggle("hide",mode!=="otros"));
  upd();
 }

 const P=(ic,t,x,pr)=>`<li><i>${ic}</i><div><b>${esc(t)}</b><span>${esc(x)}</span></div><em>${esc(pr)}</em></li>`;
 function pasoLugar(auto){const L=[];
  if(q.w===2)L.push(P("📍","En nuestra base de San Martín de la Vega",q.rec?"Te lo recogemos (a 10-15 min) y lo dejamos listo en nuestra base, con agua y luz a mano.":"Nos lo traes y lo hacemos en nuestra base, con agua y luz a mano.",q.rec?"Recogida gratis":"Incluido"));
  else if(q.w===3)L.push(P("🏕️","En el Camping El Escorial","Interior en tu parcela y exterior en el lavadero del camping. La recepción confirma antes que eres cliente y controla quién de nuestro equipo entra y sale.","Sin recargo"));
  else if(q.w===0)L.push(P("📍","En el recinto de Alcalá de Henares","Nos vemos allí el día acordado y lo hacemos en el sitio.","Incluido"));
  else L.push(P("🚐","Vamos a tu casa, parcela o nave","Llegamos con todo el equipo: maquinaria, productos, generador eléctrico y depósito de agua si hace falta. No mueves el vehículo ni pierdes el día.",auto?"+10 %":"Sin recargo"));
  if(q.sm)L.push(P("🦋","Tu vehículo está en San Martín de la Vega","Lo tenemos en cuenta al coordinar la cita contigo.",""));
  return L.join("")}
 const ENTREGA=P("📸","Entrega documentada","Fotos de antes y después, parte de trabajo firmado y seguro de responsabilidad civil durante todo el servicio.","Incluido");
 function paso(C){
  if(mode==="auto"){const r=RATES[q.v],n=NAMES[q.v],s=q.s,f=1+q.a/100,L=[];
   const IN=[["🧽","Mantenimiento de interior · unas 2 h",`Repasamos todo el interior de tu ${n.toLowerCase()}: aspirado, superficies, cocina, baño, cabina, suelos y cristales. Es más corto porque el vehículo ya viene de una limpieza nuestra (máx. 60 días).`],
    ["🧽","Limpieza interior estándar · unas 4 h",`Salón, cocina, baño, dormitorio, suelos, cristales por dentro y frigorífico de tu ${n.toLowerCase()}. Son unas 4 horas de trabajo real en una vivienda completa, con un producto distinto para cada material: tejidos, metacrilato, siliconas y juntas.`],
    ["✨","Limpieza interior intensiva · una jornada (7–8 h)",`Puesta a punto de tu ${n.toLowerCase()}: todo lo del estándar más a fondo, desmontaje de asientos cuando es seguro, tapicerías por inyección-extracción y ozono. Una jornada completa de trabajo.`]][s];
   L.push(P(IN[0],IN[1],IN[2]+" El precio va según el tamaño: cuantos más metros, más superficies que limpiar.",eur2(r[s])));
   if(s&&q.a)L.push(P("🕰️","Antigüedad · "+(q.a===10?"de 5 a 10 años":"más de 10 años"),"Plásticos, juntas y tejidos más castigados: necesitan más tiempo y más cuidado para no dañarlos.","+"+eur2(R2(r[s]*q.a/100))));
   if(q.st)L.push(P("🔍",["","Suciedad acumulada","Recuperación"][q.st],"Lo confirmamos con tus fotos antes de la cita, para que no haya sorpresas.","Con fotos"));
   if(q.ex)L.push(P("💦",q.ex===1?"Exterior básico · unas 1 h":"Exterior intensivo · 2–3 h",(q.ex===1?"Lavado a presión de carrocería, cristales y llantas, y secado completo, techo incluido. Con nuestra hidrolimpiadora y agua propia si hace falta.":"Lo del básico con detalle: mosquitos del frontal, chorretones negros, juntas, marcos de ventanas y puertas y placas solares, cuidando siliconas y cierres. Siempre limpieza, no reparación."),eur2(r[q.ex+2])));
   if(s!==2&&q.seat)L.push(P("🛋️",{39:"Tapicería · un asiento",69:"Tapicería · asientos de cabina",129:"Tapicería · cuatro plazas"}[q.seat],"Inyección-extracción: inyectamos agua con producto y la extraemos con la suciedad que hay dentro del tejido, no solo la de encima. Después dejamos ventilar para que seque.",eur2(q.seat)));
   if(q.bed)L.push(P("🛏️",q.bed===69?"Colchón individual":"Colchón doble","Inyección-extracción del colchón: saca sudor, ácaros y manchas de dentro, donde no llega el aspirado.",eur2(q.bed)));
   XT.forEach(x=>{if(q.xt.indexOf(x[0])<0||(x[0]==="oz"&&s===2))return;L.push(P("➕",x[1],x[2],eur2(x[3])))});
   L.push(pasoLugar(true));L.push(ENTREGA);
   let v="";if(s===2){const st=R2(r[1]*f),it=R2(r[2]*f),sep=R2(st+129+49),d=R2(it-sep);v=`<p class="pv">💡 Por separado: estándar + tapicería + ozono = ${eur2(sep)}. `+(d>0?`El intensivo, <b>por solo ${eur2(d)} más</b>: todo a fondo durante una jornada completa y desmontaje de asientos incluido.`:`Con el intensivo <b>te ahorras ${eur2(-d)}</b> y lo tienes todo a fondo, con desmontaje de asientos incluido.`)+`</p>`}
   return {t:"Así será tu servicio, paso a paso",b:`<ol>${L.join("")}</ol>${v}<p class="pt">Total <b>${eur2(C.total)}</b> IVA incluido: es la suma de cada paso que has elegido.</p>`}}
  if(mode==="coche"){const car=CARS[q.cv],tap=q.cx.indexOf("tap")>=0,L=[];
   L.push(P("🚗",CSRV[q.cs][0]+" · "+car[0].toLowerCase(),CSRV[q.cs][1]+". El precio va según el tamaño del coche.",eur2(car[1][q.cs])));
   if(q.seats&&!tap)L.push(P("🛋️",q.seats+(q.seats>1?" asientos textiles":" asiento textil"),"Inyección-extracción asiento por asiento: sacamos la suciedad de dentro del tejido. 24,20 € por asiento.",eur2(R2(q.seats*24.20))));
   const CX={tap:"Inyección-extracción de todos los asientos textiles: sale más a cuenta que asiento por asiento.",mal:"Maletero a fondo: moqueta, huecos, laterales y rueda de repuesto accesible.",pel:"Pelos de mascota incrustados en tapicería y moqueta, con herramienta específica."};
   CEXT.forEach(x=>{if(q.cx.indexOf(x[0])>=0)L.push(P("➕",x[1],CX[x[0]],eur2(x[2])))});
   L.push(pasoLugar(false));L.push(ENTREGA);
   return {t:"Así será tu servicio, paso a paso",b:`<ol>${L.join("")}</ol><p class="pt">Total <b>${eur2(C.total)}</b> IVA incluido: es la suma de cada paso que has elegido.</p>`}}
  if(mode==="bono"){const auto=B.tipo!=="coche",c=C,vn=(auto?NAMES[B.v]:CARS[B.cv][0]).toLowerCase(),resto=R2((c.total-c.primero)/c.visitas),L=[];
   L.push(P("🗓️",c.visitas+" visitas en 12 meses · "+BDESC[B.bono],c.comp.map(x=>x.n+" × "+x.srv.toLowerCase()+" ("+eur2(x.unit)+")").join(" + ")+". Todas para tu "+vn+".",""));
   L.push(P("💶","Lo que ahorras con el bono",`Sueltas costarían ${eur2(c.bruto)}. Con el bono pagas ${eur2(c.total)}: un ${c.pct} % menos, porque nos comprometemos juntos para todo el año y podemos planificar tus visitas.`,"−"+eur2(R2(c.bruto-c.total))));
   L.push(P("💳","Cómo pagas",`El 50 % al contratar (${eur2(c.primero)}) y el resto en una cuota en cada visita (unos ${eur2(resto)}), sin intereses.`,""));
   L.push(P("⭐","Lo que no tienes con limpiezas sueltas","Prioridad para reservar, también en temporada alta · 10 % en extras (ozono, colchones, plásticos) mientras el bono esté activo · cambio de cita sin coste avisando con 48 h.",""));
   const otros=Object.keys(BONOS).filter(k=>k!==B.bono).map(k=>{const o=auto?bonoCalc(B.v,B.a,B.base,k):bonoCalcC(B.cv,B.base,k);return `${k}: ${o.visitas} visitas, −${o.pct} %, ${eur2(o.total)}`}).join(" · ");
   L.push(P("🔍","Frente a los otros bonos",`${B.bono} es ${BDESC[B.bono].toLowerCase()} (−${c.pct} %). Los otros, para tu ${vn}: ${otros}.`,""));
   if(auto)L.push(P("💦","¿Y el exterior?",EXTN(B.v),""));
   return {t:"Tu bono, explicado",b:`<ol>${L.join("")}</ol><p class="pt">Total del bono <b>${eur2(c.total)}</b> IVA incluido.</p>`}}
  return null}
 function drawPaso(C){const el=$("paso");if(!el)return;const x=paso(C);el.classList.toggle("hide",!x);if(!x)return;
  const op=el.open;el.innerHTML=`<summary>📋 ${x.t}<small>${mode==="bono"?"Toca para ver qué incluye, cómo pagas y qué ahorras":"Toca para ver qué hacemos en cada paso y cuánto suma"}</small></summary>${x.b}`;el.open=op}
 function count(to){cancelAnimationFrame(anim);const el=$("total");if(reduce){el.textContent=eur2(to);shown=to;return}
  const from=shown,t0=performance.now(),dur=550;const step=t=>{const k=Math.min(1,(t-t0)/dur),e=1-Math.pow(1-k,3);shown=from+(to-from)*e;el.textContent=eur(Math.round(shown));if(k<1)anim=requestAnimationFrame(step);else el.textContent=eur2(to)};anim=requestAnimationFrame(step)}
 function upd(){
  const name=$("qnombre").value.trim(),town=$("qmuni").value.trim();
  if(mode==="otros"){$("vimg").src=OI(otro);$("head").textContent=otro;$("total").textContent="A consultar";shown=0;$("base").textContent="Precio a medida según vehículo, volumen y frecuencia.";$("lines").innerHTML="";$("save").textContent="";$("disc").classList.add("hide");drawPaso(null);
   msg=`Hola, soy ${name||"…"}. Quería información y precio para ${otro.toLowerCase()}${town?" en "+town:""}.`;$("wabtn").href=waLink(msg);return}
  if(mode==="bono"){const auto=B.tipo!=="coche",c=auto?bonoCalc(B.v,B.a,B.base,B.bono):bonoCalcC(B.cv,B.base,B.bono),vn=auto?NAMES[B.v]:CARS[B.cv][0];
   $("vimg").src=auto?VIMG(B.v):CIMG(B.cv);$("head").textContent="Bono "+B.bono+" · "+vn;count(c.total);
   $("base").textContent="Base "+eur2(c.total/1.21)+" + IVA "+eur2(c.total-c.total/1.21);
   $("lines").innerHTML=c.comp.map(x=>`<dt>${x.n} × ${esc(x.srv.toLowerCase())}</dt><dd>${eur2(x.unit)} / visita</dd>`).join("")+`<dt>Sin bono</dt><dd>${eur2(c.bruto)}</dd><dt>Descuento −${c.pct} %</dt><dd>−${eur2(R2(c.bruto-c.total))}</dd><dt>Al contratar (50 %)</dt><dd>${eur2(c.primero)}</dd>`+(auto?`<dt style="grid-column:1/-1;font-size:12.5px;opacity:.8">${EXTN(B.v)}</dt>`:"");
   $("save").textContent="Ahorras "+eur2(R2(c.bruto-c.total))+" en "+c.visitas+" visitas.";drawPaso(c);$("disc").classList.add("hide");
   msg=`Hola, soy ${name||"…"}. Me interesa el bono ${B.bono} (gama ${B.base==="intensiva"?"intensiva":"estándar"}) para ${vn.toLowerCase()}${auto&&B.a?" de más de "+(B.a===10?"5":"10")+" años":""}: ${eur2(c.total)} IVA incluido.`;$("wabtn").href=waLink(msg);return}
  const C=calcQ(q),auto=mode==="auto";
  $("vimg").src=auto?VIMG(q.v):CIMG(q.cv);
  $("head").textContent=auto?NAMES[q.v]+" · "+["Mantenimiento","Estándar","Intensivo"][q.s]+(q.ex?" + exterior":""):CARS[q.cv][0]+" · "+CSRV[q.cs][0];
  count(C.total);drawPaso(C);
  $("base").textContent="Base "+eur2(C.total/1.21)+" + IVA "+eur2(C.total-C.total/1.21);
  $("lines").innerHTML=C.L.map(l=>`<dt>${esc(l[0])}</dt><dd>${l[1]?eur2(l[1]):"Incluido"}</dd>`).join("")+(C.pct?`<dt>Vehículo en San Martín −5 %</dt><dd>−${eur2(C.desc)}</dd>`:"");
  const dsc=$("disc");dsc.classList.toggle("hide",!C.conCuenta||C.pct>=10);
  if(C.conCuenta)dsc.innerHTML=`<span>Con tu cuenta (−10 % en el 1.er servicio, no acumulable)</span><b>${eur2(C.conCuenta)}</b>`;
  $("save").textContent=q.st===2?"Recuperación: lo valoramos con tus fotos antes de confirmar.":"";
  msg=`Hola, soy ${name||"…"}. Presupuesto web: ${$("head").textContent}. Total ${eur2(C.total)} IVA incluido${q.w===3?". Soy cliente del Camping El Escorial, parcela o reserva "+(q.parc||"…"):q.sm?". Mi vehículo está en San Martín de la Vega":town?". El vehículo está en "+town:""}. Os mando fotos.`;
  $("wabtn").href=waLink(msg);
 }
 function setMode(m){mode=m;document.querySelectorAll("#tipo button").forEach(b=>b.setAttribute("aria-pressed",b.dataset.m===m));if(m==="auto"||m==="coche")q.tipo=m==="coche"?"coche":"auto";drawCfg()}
 $("tipo").addEventListener("click",e=>{const b=e.target.closest("button");if(b)setMode(b.dataset.m)});
 $("cfg").addEventListener("change",e=>{const t=e.target;if(t.id==="wsel"){q.w=+t.value;if(q.w!==2)q.rec=false;if(q.w===3)q.sm=false;const y=window.scrollY;drawCfg();window.scrollTo(0,y)}else if(t.id==="campok"){q.campOk=t.checked}});
 $("cfg").addEventListener("input",e=>{if(e.target.id==="parc")q.parc=e.target.value});
 $("cfg").addEventListener("click",e=>{const b=e.target.closest("[data-k]");if(!b||b.disabled)return;const k=b.dataset.k,val=JSON.parse(b.dataset.val);
  if(k==="xt"||k==="cx"){const a=q[k],i=a.indexOf(val);if(i>=0)a.splice(i,1);else a.push(val);if(k==="cx"&&val==="tap")q.seats=0}
  else if(k==="st"){q.st=val}
  else if(k==="w"){q.w=val;if(val!==2)q.rec=false}
  else if(k==="otro")otro=val;
  else if(k==="btipo")B.tipo=val;else if(k==="bv")B.v=val;else if(k==="ba")B.a=val;else if(k==="bcv")B.cv=val;else if(k==="bbase")B.base=val;else if(k==="bono")B.bono=val;
  else q[k]=val;
  const y=window.scrollY;drawCfg();window.scrollTo(0,y)});
 cf.addEventListener("input",upd);
 $("copy").addEventListener("click",async()=>{try{await navigator.clipboard.writeText(msg);$("toast").textContent="Copiado."}catch(e){$("toast").textContent="No se pudo copiar; usa el botón de WhatsApp."}setTimeout(()=>$("toast").textContent="",3000)});
 $("valeb").addEventListener("click",async()=>{const c=$("qvale").value.trim().toUpperCase(),o=$("valei");if(!c)return;o.textContent="Comprobando…";
  try{const r=await fetch(ENDPOINT,{method:"POST",headers:{"Content-Type":"text/plain;charset=utf-8"},body:JSON.stringify({action:"pVale",data:{codigo:c,email:$("qemail").value.trim(),device}})});const j=await r.json();
   if(!j.ok)throw Error(j.error);o.style.color="var(--ok)";o.textContent="✓ Vale "+j.data.codigo+" · saldo "+eur2(j.data.saldo)+". Se descuenta del total."}catch(e){o.style.color="#a33b1f";o.textContent=e.message||"No se pudo comprobar."}});
 cf.addEventListener("submit",async e=>{e.preventDefault();const st=$("fstatus");st.className="fstatus";
  if(!cf.checkValidity()){cf.reportValidity();return}
  if((mode==="auto"||mode==="coche")&&q.w===3){if(!String(q.parc||"").trim()){st.className="fstatus err";st.textContent="Escribe tu nº de parcela o de reserva en el camping.";$("parc")&&$("parc").focus();return}if(!q.campOk){st.className="fstatus err";st.textContent="Marca que aceptas que pasemos tus datos a la recepción del camping.";return}}
  const v=id=>$(id).value.trim();
  let data=Object.assign({nombre:v("qnombre"),telefono:v("qtel"),email:v("qemail"),municipio:v("qmuni"),notas:v("qnotas").slice(0,600),privacidad:$("priv").checked,ofertas:$("ofer").checked,web_trap:$("trap").value},proc(""));
  if(mode==="otros"){data.info=otro==="Flota de empresa"?"Flota de empresa":otro}
  else{Object.assign(data,{modelo:v("qmodelo"),matricula:v("qmat").toUpperCase(),vale:v("qvale").toUpperCase(),sel:selOf(q)})}
  const btn=$("sendBtn");btn.disabled=true;btn.textContent="Enviando…";
  const r=await postForm(data);btn.disabled=false;btn.textContent="Enviar solicitud";
  if(r.ok){$("fdata").classList.add("hide");$("sent").classList.remove("hide");$("sentRef").textContent=r.numero||"";$("sentLink").href=AREA+"?origen="+encodeURIComponent(ORIGEN)+"#"+(mode==="otros"?"s=":"fotos=")+encodeURIComponent(r.t);$("sent").scrollIntoView({behavior:reduce?"auto":"smooth",block:"center"})}
  else{st.classList.add("err");st.textContent=r.error}});
 applyHash=()=>{const h=location.hash.slice(1);if(!h)return;const p=h.split("-");
  if(p[0]==="coche")setMode("coche");else if(p[0]==="otros")setMode("otros");
  else if(p[0]==="bono"){const m={escapadas:"Escapadas",temporadas:"Temporadas",siempre:"Siempre a punto"}[p[1]];if(m)B.bono=m;if(p[2]==="intensiva"||p[2]==="estandar")B.base=p[2];const vm=/^([ac])(\d)$/.exec(p[3]||"");if(vm){const n=+vm[2];if(vm[1]==="c"&&n<CARS.length){B.tipo="coche";B.cv=n}else if(vm[1]==="a"&&n<NAMES.length){B.tipo="auto";B.v=n}}setMode("bono")}
  else if(p[0]==="suelta"){if(p[1]==="int")q.s=2;else q.s=1;if(p[2]==="ozono"&&q.s!==2&&q.xt.indexOf("oz")<0)q.xt.push("oz");setMode("auto")}
  else if(p[0]==="v"){const i={mini:0,cmed:1,cgran:2,carp:3,carg:4,perf:5,capu:6,integ:7}[p[1]];if(i!=null){q.v=i;B.v=i}setMode("auto")}};
 setMode("auto");applyHash();window.addEventListener("hashchange",applyHash);
}

/* ====== TABLA INTERACTIVA DE BONOS (página Bonos) ====== */
const bw=$("bonoWidget");
if(bw){let base="estandar";
 $("bveh").innerHTML=NAMES.map((n,i)=>`<option value="a${i}" ${i===5?"selected":""}>${n}</option>`).join("")+CARS.map((c,i)=>`<option value="c${i}">${c[0]}</option>`).join("");
 const draw=()=>{const s=$("bveh").value,car=s[0]==="c",i=+s.slice(1);
  $("bcards").innerHTML=Object.keys(BONOS).map(k=>{const r=car?bonoCalcC(i,base,k):bonoCalc(i,0,base,k);const id={Escapadas:"escapadas",Temporadas:"temporadas","Siempre a punto":"siempre"}[k];return `<article class="bn ${k==="Temporadas"?"rec":""}">${k==="Temporadas"?'<span class="badge">El más elegido</span>':""}<h3>${k}</h3><p class="note" style="margin:0">${r.visitas} visitas · ${BDESC[k]}</p><div class="tot">${eur2(r.total)}</div><div class="per">${eur2(R2(r.total/r.visitas))} de media por visita</div><dl><dt class="full">Incluye</dt><dd class="full">${compoTxt(r.comp)}${car?"":`<br><small style="opacity:.8">${EXTN(i)}</small>`}</dd><dt>Ahorras</dt><dd>${eur2(R2(r.bruto-r.total))} (−${r.pct} %)</dd><dt>Al contratar (50 %)</dt><dd>${eur2(r.primero)}</dd></dl><a class="btn b-navy" style="margin-top:14px" href="presupuesto.html#bono-${id}-${base}-${s}">Calcular con mis datos</a></article>`}).join("")};
 $("bveh").addEventListener("change",draw);
 $("bgseg").addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;base=b.dataset.g;$("bgseg").querySelectorAll("button").forEach(x=>x.setAttribute("aria-pressed",x===b));draw()});
 draw();
}

/* ====== TABLA DE TARIFAS (Servicios) ====== */
const tt=$("tarifas");
if(tt){tt.innerHTML=`<thead><tr><th>Vehículo</th><th>Mantenimiento*</th><th>Estándar</th><th>Intensivo</th><th>Exterior básico</th><th>Exterior intensivo</th></tr></thead><tbody>`+RATES.map((r,i)=>`<tr><td>${NAMES[i]}</td><td>${eur2(r[0])}</td><td class="hl">${eur2(r[1])}</td><td>${eur2(r[2])}</td><td>+${eur2(r[3])}</td><td>+${eur2(r[4])}</td></tr>`).join("")+`</tbody>`}

/* ====== TARJETA REGALO ====== */
const gf=$("gift");
if(gf){const T={esencial:[200,"Esencial","Limpieza interior"],completa:[250,"Completa","Interior + exterior"],premium:[300,"Premium","Interior + exterior + un extra"],libre:[0,"Importe libre","Para uno o varios servicios"]};
 let gm="";
 const up=()=>{const t=gf.gt.value,f=gf.gfmt.value;$("libreRow").classList.toggle("hide",t!=="libre");
  const val=t==="libre"?+gf.gimp.value:T[t][0];if(t==="libre")gf.gfmt.value="digital";
  $("gfmtImp").disabled=t==="libre";
  $("cv").textContent=eur(val);$("cn").textContent="Tarjeta "+T[t][1]+" · "+T[t][2];
  const para=$("gpara").value.trim(),de=$("gde").value.trim(),ded=$("gded").value.trim();
  $("cpara").textContent=para?"Para "+para:"Para quien más quieras";$("cmsg").textContent=ded||"Que tu próximo viaje empiece como se merece.";$("cde").textContent=de?"De "+de:"";
  gm=`Hola, quiero una tarjeta regalo ${T[t][1]} de ${eur(val)} en formato ${gf.gfmt.value==="digital"?"digital (PDF)":"impreso en caja regalo"}.`+(para?` Para: ${para}.`:"")+(de?` De: ${de}.`:"")+(ded?` Dedicatoria: «${ded}».`:"");
  $("gwa").href=waLink(gm)};
 gf.addEventListener("input",up);gf.addEventListener("change",up);up();
 gf.addEventListener("submit",async e=>{e.preventDefault();const st=$("gstatus"),b=$("gsend"),v=id=>$(id).value.trim();
  const t=gf.gt.value,val=t==="libre"?+gf.gimp.value:T[t][0];
  if(!v("gnombre")||v("gtel").replace(/\D/g,"").length<9||!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v("gemail"))){st.textContent="Rellena tu nombre, teléfono y correo.";return}
  if(!$("gpriv").checked){st.textContent="Acepta la política de privacidad para continuar.";return}
  b.disabled=true;st.textContent="Enviando…";
  const data=Object.assign({nombre:v("gnombre"),telefono:v("gtel"),email:v("gemail"),emailPara:v("gemailpara"),tipo:t,importe:val,formato:gf.gfmt.value,para:v("gpara"),de:v("gde"),dedicatoria:v("gded"),privacidad:true,ofertas:$("gofer").checked,web_trap:v("gtrap")},proc("g"));
  const r=await postForm(data,"pRegalo");b.disabled=false;
  if(!r.ok){st.textContent=r.error;return}
  st.textContent="";$("gref").textContent=r.ref||"—";$("gtot").textContent=eur(r.total||val);$("gdata").classList.add("hide");$("gsent").classList.remove("hide");$("gsent").scrollIntoView({behavior:"smooth",block:"center"})});
}
/* ---------- Formulario de empresas y flotas: envía la petición a EM Operaciones ---------- */
const fl=$("fleet");
if(fl){fl.addEventListener("submit",async e=>{e.preventDefault();const st=$("ffstatus"),b=$("fsend"),v=id=>($(id)?$(id).value.trim():"");
  const tipos=[...fl.querySelectorAll('input[name="ftype"]:checked')].map(x=>x.value);
  if(!v("fcomp")||!v("fcname")||v("fphone").replace(/\D/g,"").length<9||!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v("femail"))||!v("ftown")){st.textContent="Rellena empresa, persona de contacto, teléfono, correo y dónde están los vehículos.";return}
  if(!tipos.length){st.textContent="Marca al menos un tipo de vehículo.";return}
  if(!$("fpriv").checked){st.textContent="Acepta la política de privacidad para continuar.";return}
  const sector=fl.dataset.sector||"";
  const notas=[sector&&"Sector: "+sector,"Vehículos: "+v("fcount")+" ("+tipos.join(", ")+")","Frecuencia: "+v("ffreq"),v("fnotes")].filter(Boolean).join(". ").slice(0,600);
  const data={nombre:v("fcname"),telefono:v("fphone"),email:v("femail"),empresa:v("fcomp"),municipio:v("ftown"),info:fl.dataset.info||"Flota de empresa",modelo:tipos.join(", ").slice(0,80),notas,privacidad:true,ofertas:!!($("fofer")&&$("fofer").checked),web_trap:v("ftrap"),
    origen:ORIGEN,conocio:v("fconocio"),colaborador:v("fcolab"),pagina:location.pathname.split("/").pop().replace(".html","")||"inicio",device};
  b.disabled=true;st.textContent="Enviando…";const r=await postForm(data);b.disabled=false;
  if(!r.ok){st.textContent=r.error||"No se ha podido enviar. Escríbenos por WhatsApp al 614 065 526.";return}
  fl.innerHTML='<h3>¡Recibido!</h3><p>Gracias, '+esc(data.nombre.split(" ")[0])+'. Te hemos enviado un correo de confirmación'+(r.numero?' (referencia <b>'+esc(r.numero)+'</b>)':'')+' y te llamamos lo antes posible para preparar la propuesta.</p>';
  fl.scrollIntoView({behavior:"smooth",block:"center"})})}
}
/* 10/12 · antes y después: el deslizador mueve la línea; al verlo por primera vez hace un pequeño barrido */
document.querySelectorAll('.ba').forEach(b=>{const r=b.querySelector('input'),set=v=>b.style.setProperty('--p',v+'%');r.addEventListener('input',()=>set(r.value));set(r.value);
 if('IntersectionObserver'in window){const io=new IntersectionObserver(e=>{if(e[0].isIntersecting){io.disconnect();let t=0;const an=()=>{t+=1/60;const v=50+38*Math.sin(t*2.2)*Math.exp(-t*.9);r.value=v;set(v);if(t<3)requestAnimationFrame(an);else{r.value=50;set(50)}};if(!matchMedia('(prefers-reduced-motion: reduce)').matches)requestAnimationFrame(an)}},{threshold:.5});io.observe(b)}});

/* ---------- Aviso de cookies y almacenamiento ---------- */
(()=>{
  const setCk=v=>{try{localStorage.setItem("emw:ck",v);
    if(v==="si")["origen","device"].forEach(k=>{const x=sessionStorage.getItem("emw:"+k);if(x!=null)localStorage.setItem("emw:"+k,x)});
    else["origen","device"].forEach(k=>localStorage.removeItem("emw:"+k))}catch(e){}};
  const rb=document.getElementById("ckReset");
  if(rb)rb.addEventListener("click",()=>{try{localStorage.removeItem("emw:ck")}catch(e){}location.reload()});
  let ck=null;try{ck=localStorage.getItem("emw:ck")}catch(e){}
  if(ck==="si"||ck==="no")return;
  const b=document.createElement("div");b.className="ckbar";b.setAttribute("role","dialog");b.setAttribute("aria-label","Aviso de cookies");
  b.innerHTML='<p>No usamos cookies de publicidad. Solo, si nos dejas, recordamos durante 30 días de dónde nos has conocido para saber qué canal funciona. <a href="aviso-legal.html#cookies">Más info</a></p><div><button type="button" class="btn b-ghost" data-ck="no">Solo necesarias</button><button type="button" class="btn b-gold" data-ck="si">Aceptar</button></div>';
  b.addEventListener("click",e=>{const x=e.target.closest("[data-ck]");if(!x)return;setCk(x.dataset.ck);b.remove()});
  document.body.appendChild(b);
})();

/* ---------- Botón de reseñas: se muestra en cuanto haya enlace ---------- */
const RESENAS="https://g.page/r/CWYO7C4tHy8HEBM/review"; /* pega aquí el enlace de «Pedir reseñas» de la ficha de Google (g.page/r/…/review) */
if(RESENAS)document.querySelectorAll("[data-resena]").forEach(a=>{a.href=RESENAS;a.hidden=false});
