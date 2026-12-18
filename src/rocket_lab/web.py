"""Trilingual page (EN default, PT/ES selector, saved preference)."""
PAGE = r'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Rocket Equation Lab · ARA 1422</title>
<style>
:root{--acc:#fb923c;--acc2:#facc15;--bg:#070b12;--card:rgba(255,255,255,.055);--line:rgba(255,255,255,.13);--txt:#f2f6fb;--mut:#9fb2c3}
*{box-sizing:border-box}body{margin:0;font-family:ui-rounded,system-ui,-apple-system,"Segoe UI",sans-serif;background:radial-gradient(900px 500px at 85% -10%,color-mix(in srgb,var(--acc) 26%,transparent),transparent 60%),radial-gradient(700px 480px at -10% 110%,color-mix(in srgb,var(--acc2) 18%,transparent),transparent 60%),var(--bg);color:var(--txt);min-height:100vh}
.wrap{max-width:1120px;margin:0 auto;padding:26px 18px 44px}
header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.brand{display:flex;gap:14px;align-items:center;flex-wrap:wrap}
.pill{background:var(--card);border:1px solid var(--line);border-radius:999px;padding:9px 16px;backdrop-filter:blur(10px);font-weight:700}
.pill b{color:var(--acc)}
.langs{display:flex;gap:6px;background:var(--card);border:1px solid var(--line);border-radius:999px;padding:5px}
.langs button{border:0;background:transparent;color:var(--mut);font-weight:800;padding:7px 14px;border-radius:999px;cursor:pointer}
.langs button.on{background:var(--acc);color:#10131a}
h1{font-size:clamp(30px,5vw,52px);margin:26px 0 6px;letter-spacing:-.02em}
.sub{color:var(--mut);font-size:17px;max-width:720px;line-height:1.5}
.grid{display:grid;gap:18px;margin-top:26px}
.grid.tower{grid-template-columns:230px 1fr 1fr}.grid.board{grid-template-columns:1fr 1fr}.grid.stage{grid-template-columns:1fr 1.15fr}.grid.arc{grid-template-columns:1fr 1fr}
.heroWide{grid-column:1/-1;text-align:center}
.card{background:var(--card);border:1px solid var(--line);border-radius:26px;padding:22px;backdrop-filter:blur(14px);box-shadow:0 24px 60px rgba(0,0,0,.35)}
.card h2{margin:0 0 16px;font-size:15px;text-transform:uppercase;letter-spacing:.14em;color:var(--acc)}
.heroSvg{width:100%;height:auto;max-height:340px}
.grid.tower .heroSvg{max-height:420px}
.heroLab{text-align:center;color:var(--mut);font-weight:700;margin-top:8px}
label{display:block;color:var(--mut);font-size:13px;font-weight:700;margin:0 0 6px}
.field{margin-bottom:14px}
input{width:100%;background:rgba(0,0,0,.35);border:1px solid var(--line);border-radius:14px;color:var(--txt);padding:12px 14px;font-size:16px;font-variant-numeric:tabular-nums}
input:focus{outline:2px solid var(--acc);border-color:transparent}
.btns{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}
button.act{border:0;border-radius:999px;padding:13px 24px;font-weight:800;font-size:15px;cursor:pointer;background:linear-gradient(120deg,var(--acc),var(--acc2));color:#10131a}
button.ghost{background:transparent;color:var(--txt);border:1px solid var(--line)}
.big{font-size:clamp(38px,6vw,62px);font-weight:900;letter-spacing:-.03em;line-height:1}
.big small{font-size:18px;color:var(--acc);font-weight:800}
.verdict{display:inline-block;margin:14px 0 4px;padding:8px 16px;border-radius:999px;background:color-mix(in srgb,var(--acc) 20%,transparent);border:1px solid var(--acc);font-weight:800}
.row{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;padding:11px 2px;border-bottom:1px dashed var(--line)}
.row span{color:var(--mut)} .row b{font-variant-numeric:tabular-nums;text-align:right}
.note{margin-top:18px;color:var(--mut);line-height:1.55;background:rgba(0,0,0,.25);border:1px solid var(--line);border-radius:18px;padding:16px 18px}
.err{color:#fda4af;font-weight:700;min-height:20px;margin-top:10px}
footer{margin-top:26px;color:var(--mut);font-size:13px;text-align:center}
@media(max-width:820px){.grid.tower,.grid.board,.grid.stage,.grid.arc{grid-template-columns:1fr}}
</style></head><body><div class="wrap">
<header><div class="brand"><span class="pill">ARA <b>1422</b></span><span class="pill">127.0.0.1:14220</span></div>
<nav class="langs" aria-label="Language"><button data-lang="en" class="on">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<main class="grid tower">
<section class="card"><svg viewBox="0 0 200 340" class="heroSvg" aria-hidden="true"><rect x="70" y="18" width="60" height="300" rx="26" fill="rgba(255,255,255,.06)" stroke="#fb923c" stroke-width="2"/><rect id="gaugeFill" x="78" y="90" width="44" height="220" rx="18" fill="url(#hg)"/><defs><linearGradient id="hg" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#fb923c"/><stop offset="1" stop-color="#facc15"/></linearGradient></defs><g stroke="rgba(255,255,255,.45)"><path d="M48 60h18M48 120h18M48 180h18M48 240h18M48 300h18"/></g><path d="M138 96l34-14v28z" fill="#fb923c"/><circle cx="100" cy="18" r="7" fill="#facc15"/></svg><p class="heroLab" data-i18n="hero"></p></section>
<section class="card"><h2 data-i18n="inputs"></h2><div id="fields"></div>
<div class="btns"><button class="act" id="calc" data-i18n="calculate"></button><button class="act ghost" id="demo" data-i18n="demoBtn"></button></div>
<p class="err" id="err"></p></section>
<section class="card"><h2 data-i18n="results"></h2><div class="big" id="big">—</div>
<div><span class="verdict" id="verdict" hidden></span></div><div id="rows"></div>
<p class="note" data-i18n="note"></p></section>
</main><footer data-i18n="footer"></footer></div>
<script>
var I18N={"en":{"inputs":"Inputs","calculate":"Calculate","demoBtn":"Load demo","results":"Results","error":"Check the inputs: values must be positive and consistent.","footer":"Local-first · runs only on 127.0.0.1 · no telemetry · English / Português / Español","title":"Rocket Equation Lab","subtitle":"Delta-v and mass-ratio laboratory for honest rocket arithmetic.","hero":"Fuel gauge tower","note":"Tsiolkovsky ideal: no gravity, drag or steering losses. Real ascent to orbit loses roughly 1.5–2 km/s to those.","f_isp_s":"Specific impulse Isp (s)","f_wet_mass_kg":"Wet mass (kg)","f_dry_mass_kg":"Dry mass incl. payload (kg)","f_payload_kg":"Payload (kg)","f_target_dv_m_s":"Target delta-v (m/s)","r_delta_v_m_s":"Delta-v available","r_mass_ratio":"Mass ratio m0/mf","r_propellant_kg":"Propellant mass","r_propellant_fraction":"Propellant fraction","r_payload_fraction":"Payload fraction","r_exhaust_velocity_m_s":"Exhaust velocity","r_propellant_for_target_kg":"Propellant needed for target","r_margin_m_s":"Margin vs target","v_feasible":"Target reachable with this stage","v_short":"Short of the target — add stages or Isp"},"pt":{"inputs":"Entradas","calculate":"Calcular","demoBtn":"Carregar demo","results":"Resultados","error":"Confira as entradas: valores devem ser positivos e consistentes.","footer":"Local e privado · roda só em 127.0.0.1 · sem telemetria · English / Português / Español","title":"Rocket Equation Lab","subtitle":"Laboratório de delta-v e razão de massa para contas honestas de foguete.","hero":"Torre medidora de propelente","note":"Tsiolkovsky ideal: sem perdas de gravidade, arrasto ou direção. A subida real à órbita perde ~1,5–2 km/s nisso.","f_isp_s":"Impulso específico Isp (s)","f_wet_mass_kg":"Massa úmida (kg)","f_dry_mass_kg":"Massa seca c/ carga (kg)","f_payload_kg":"Carga útil (kg)","f_target_dv_m_s":"Delta-v alvo (m/s)","r_delta_v_m_s":"Delta-v disponível","r_mass_ratio":"Razão de massa m0/mf","r_propellant_kg":"Massa de propelente","r_propellant_fraction":"Fração de propelente","r_payload_fraction":"Fração de carga útil","r_exhaust_velocity_m_s":"Velocidade de exaustão","r_propellant_for_target_kg":"Propelente p/ o alvo","r_margin_m_s":"Margem vs alvo","v_feasible":"Alvo alcançável com este estágio","v_short":"Abaixo do alvo — some estágios ou Isp"},"es":{"inputs":"Entradas","calculate":"Calcular","demoBtn":"Cargar demo","results":"Resultados","error":"Revisa las entradas: los valores deben ser positivos y consistentes.","footer":"Local y privado · solo en 127.0.0.1 · sin telemetría · English / Português / Español","title":"Rocket Equation Lab","subtitle":"Laboratorio de delta-v y razón de masa para cálculos honestos de cohetes.","hero":"Torre medidora de propelente","note":"Tsiolkovsky ideal: sin pérdidas de gravedad, arrastre o dirección. El ascenso real a órbita pierde ~1,5–2 km/s en eso.","f_isp_s":"Impulso específico Isp (s)","f_wet_mass_kg":"Masa húmeda (kg)","f_dry_mass_kg":"Masa seca con carga (kg)","f_payload_kg":"Carga útil (kg)","f_target_dv_m_s":"Delta-v objetivo (m/s)","r_delta_v_m_s":"Delta-v disponible","r_mass_ratio":"Razón de masa m0/mf","r_propellant_kg":"Masa de propelente","r_propellant_fraction":"Fracción de propelente","r_payload_fraction":"Fracción de carga útil","r_exhaust_velocity_m_s":"Velocidad de escape","r_propellant_for_target_kg":"Propelente para el objetivo","r_margin_m_s":"Margen vs objetivo","v_feasible":"Objetivo alcanzable con esta etapa","v_short":"Por debajo del objetivo — suma etapas o Isp"}};
var FIELDS=[{"id": "isp_s", "def": 320}, {"id": "wet_mass_kg", "def": 120000}, {"id": "dry_mass_kg", "def": 18000}, {"id": "payload_kg", "def": 6000}, {"id": "target_dv_m_s", "def": 9400}], RESULTS=[{"id": "delta_v_m_s", "unit": "m/s"}, {"id": "mass_ratio", "unit": ""}, {"id": "propellant_kg", "unit": "kg"}, {"id": "propellant_fraction", "unit": ""}, {"id": "payload_fraction", "unit": ""}, {"id": "exhaust_velocity_m_s", "unit": "m/s"}, {"id": "propellant_for_target_kg", "unit": "kg"}, {"id": "margin_m_s", "unit": "m/s"}], ENDPOINT="/api/lab";
var lang=localStorage.getItem("ara1422-lang")||"en"; if(!I18N[lang]) lang="en";
var last=null;
function t(k){return I18N[lang][k]||k;}
function fmt(v){ if(typeof v!=="number") return String(v); var a=Math.abs(v);
  if(a>=10000) return v.toLocaleString("en-US",{maximumFractionDigits:0});
  if(a>=100) return v.toFixed(1); if(a>=1) return v.toFixed(3).replace(/0+$/,"").replace(/\.$/,"");
  return v.toFixed(4).replace(/0+$/,"").replace(/\.$/,""); }
function buildFields(){ var box=document.getElementById("fields"); box.innerHTML="";
  FIELDS.forEach(function(f){ var d=document.createElement("div"); d.className="field";
    var l=document.createElement("label"); l.textContent=t("f_"+f.id); l.htmlFor="in_"+f.id;
    var i=document.createElement("input"); i.id="in_"+f.id; i.type="number"; i.step="any"; i.value=f.def;
    d.appendChild(l); d.appendChild(i); box.appendChild(d); }); }
function render(){ if(!last) return; var r=last.result||last;
  var first=RESULTS[0]; document.getElementById("big").innerHTML=fmt(r[first.id])+" <small>"+first.unit+"</small>";
  var vd=document.getElementById("verdict");
  if(r.verdict){ vd.hidden=false; vd.textContent=t("v_"+r.verdict); } else vd.hidden=true;
  var rows=document.getElementById("rows"); rows.innerHTML="";
  RESULTS.forEach(function(x){ var d=document.createElement("div"); d.className="row";
    var s=document.createElement("span"); s.textContent=t("r_"+x.id);
    var b=document.createElement("b"); b.textContent=fmt(r[x.id])+(x.unit?" "+x.unit:"");
    d.appendChild(s); d.appendChild(b); rows.appendChild(d); }); }
function applyLang(){ document.documentElement.lang=lang==="pt"?"pt-BR":lang;
  document.querySelectorAll("[data-i18n]").forEach(function(el){ el.textContent=t(el.getAttribute("data-i18n")); });
  document.querySelectorAll(".langs button").forEach(function(b){ b.classList.toggle("on",b.getAttribute("data-lang")===lang); });
  var keep={}; FIELDS.forEach(function(f){ var i=document.getElementById("in_"+f.id); if(i) keep[f.id]=i.value; });
  buildFields(); FIELDS.forEach(function(f){ if(keep[f.id]!==undefined) document.getElementById("in_"+f.id).value=keep[f.id]; });
  render(); }
document.querySelectorAll(".langs button").forEach(function(b){ b.addEventListener("click",function(){
  lang=b.getAttribute("data-lang"); localStorage.setItem("ara1422-lang",lang); applyLang(); }); });
function collect(){ var o={}; FIELDS.forEach(function(f){ o[f.id]=parseFloat(document.getElementById("in_"+f.id).value); }); return o; }
document.getElementById("calc").addEventListener("click",function(){
  fetch(ENDPOINT,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(collect())})
   .then(function(r){ if(!r.ok) throw new Error("bad"); return r.json(); })
   .then(function(j){ last=j; document.getElementById("err").textContent=""; render(); })
   .catch(function(){ document.getElementById("err").textContent=t("error"); }); });
document.getElementById("demo").addEventListener("click",function(){
  fetch("/api/demo").then(function(r){return r.json();}).then(function(j){ last=j;
    if(j.input) FIELDS.forEach(function(f){ if(j.input[f.id]!==undefined) document.getElementById("in_"+f.id).value=j.input[f.id]; });
    document.getElementById("err").textContent=""; render(); }); });
applyLang();
fetch("/api/demo").then(function(r){return r.json();}).then(function(j){ last=j; render(); }).catch(function(){});
</script></body></html>
'''
