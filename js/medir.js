/* Medición anónima de visitas (PostHog, servidores de la UE). Sin cookies ni almacenamiento.
   Nunca se lee ni se envía lo que se escribe en los formularios.
   No mide si la persona eligió «Solo necesarias» o su navegador pide no ser rastreado. */
(()=>{
"use strict";
const KEY="phc_uPhXQP4uHsfwa7BKcHB3DCxymdW5qtg5KTAphomQAxvY",URL_="https://eu.i.posthog.com/e/";
if(!/^(www\.)?efectomariposaclean\.es$/.test(location.hostname))return;
const n=navigator;if(n.webdriver)return;
const no=()=>{try{if(localStorage.getItem("emw:ck")==="no")return true}catch(e){}return n.doNotTrack==="1"||n.globalPrivacyControl===true};
const ua=n.userAgent;let TZ="Europe/Madrid";try{TZ=Intl.DateTimeFormat().resolvedOptions().timeZone||TZ}catch(e){}
const par=new URLSearchParams(location.search),lim=v=>String(v||"").replace(/[^\w.\- ]/g,"").slice(0,40);
const utm={};["utm_source","utm_medium","utm_campaign","utm_content"].forEach(k=>{const v=lim(par.get(k));if(v)utm[k]=v});
const origen=lim(par.get("origen")).toUpperCase();
let ref="";try{ref=document.referrer?new URL(document.referrer).hostname:""}catch(e){}
if(ref===location.hostname)ref="";
const base=()=>Object.assign({$cookieless_mode:true,$process_person_profile:false,$host:location.host,$pathname:location.pathname,
 $current_url:location.origin+location.pathname,$raw_user_agent:ua,$referrer:ref?"https://"+ref+"/":"$direct",$referring_domain:ref||"$direct",
 $device_type:/iPad|Tablet/i.test(ua)?"Tablet":/Mobi|Android|iPhone/i.test(ua)?"Mobile":"Desktop",
 $browser:/Instagram/.test(ua)?"Instagram":/TikTok|musical_ly|BytedanceWebview/.test(ua)?"TikTok":/FBA[NV]/.test(ua)?"Facebook":/Edg/.test(ua)?"Microsoft Edge":/Firefox|FxiOS/.test(ua)?"Firefox":/Chrome|CriOS/.test(ua)?"Chrome":/Safari/.test(ua)?"Safari":"Otro",
 $lib:"web",$lib_version:"em-1",$device_id:null,$is_identified:false,$timezone:TZ,token:KEY},utm,origen?{origen}:{});
const id=()=>crypto.randomUUID?crypto.randomUUID():"10000000-1000-4000-8000-100000000000".replace(/[018]/g,c=>(+c^crypto.getRandomValues(new Uint8Array(1))[0]&15>>+c/4).toString(16));
const medir=(ev,p)=>{if(no())return;try{fetch(URL_,{method:"POST",keepalive:true,credentials:"omit",referrerPolicy:"no-referrer",headers:{"Content-Type":"text/plain"},
 body:JSON.stringify({api_key:KEY,batch:[{uuid:id(),event:ev,properties:Object.assign(base(),{distinct_id:"$posthog_cookieless"},p||{}),timestamp:new Date().toISOString()}],sent_at:new Date().toISOString()})}).catch(()=>{})}catch(e){}};
const hechos={};const una=(ev,p)=>{if(hechos[ev])return;hechos[ev]=1;medir(ev,p)};
medir("$pageview",{title:document.title});

/* Embudo de la calculadora: la toca → llega a sus datos → pulsa enviar → solicitud recibida */
const c=document.getElementById("calc"),fd=document.getElementById("fdata"),sent=document.getElementById("sent");
if(c){
 const toca=e=>{if(!e.isTrusted)return;if(fd&&fd.contains(e.target))una("calc_2_datos");else una("calc_1_empieza")};
 c.addEventListener("click",e=>{if(e.target.closest("button,input,select,label"))toca(e)});c.addEventListener("change",toca);
 c.addEventListener("submit",()=>una("calc_3_pulsa_enviar"));
 if(sent)new MutationObserver(()=>{if(!sent.classList.contains("hide"))una("calc_4_solicitud_recibida")}).observe(sent,{attributes:true,attributeFilter:["class"]});
}
/* Contactos: solo qué botón, nunca el mensaje */
document.addEventListener("click",e=>{const a=e.target.closest("a[href]");if(!a||!e.isTrusted)return;const h=a.href;
 if(/^https:\/\/(wa\.me|api\.whatsapp\.com)\//.test(h))medir("clic_whatsapp");
 else if(h.startsWith("tel:"))medir("clic_llamar");
 else if(/em-operaciones\/cliente/.test(h))medir("clic_area_clientes")},true);
})();
