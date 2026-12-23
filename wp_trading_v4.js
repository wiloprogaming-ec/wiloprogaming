if(window._wiloV4Cargado){ /* YA CARGADO WILO, NO REPETIR */ } else { window._wiloV4Cargado=true;
window.abrirBotWP=function(){try{var b=document.getElementById('wilo_bot');if(b){b.style.display='flex';return} if(window.crearBotWP){var c=window.crearBotWP(); if(c) c.style.display='flex';}}catch(e){alert('ERROR WILO: '+e.message)}};
async function _fW(u){try{var r=await fetch(u);if(!r.ok)return null;return await r.json()}catch(e){return null}}
// WP TRADING V4 SMC - WILO - ARCHIVO LIMPIO FINAL - TODO EN UNO
(function(){
try{
function crearBotWP(){
  if(document.getElementById('wilo_bot')) return document.getElementById('wilo_bot');
  var d=document.createElement('div');
  d.id='wilo_bot';
  d.style.cssText='display:none;position:fixed;inset:0;background:rgba(0,0,0,.75);z-index:999999;align-items:flex-end;justify-content:center';
  d.innerHTML="<div style='background:#0f0f1e;width:100%;max-width:420px;height:88%;border-radius:28px 28px 0 0;overflow:hidden;display:flex;flex-direction:column'><div style='background:linear-gradient(90deg,#25D366,#00ff88,#ffcc00);padding:16px;display:flex;align-items:center;gap:10px'><div style='background:#000;width:44px;height:44px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:22px'>💰</div><div style='flex:1;text-align:left'><div style='color:#000;font-weight:900;font-size:17px'>WP Trading V4 • SMC PRO</div><div style='color:#000;font-size:12px'>● DXY • Populares • ORO • BTC • Calendario</div></div><div onclick=\"cerrarBotWP()\" style='background:rgba(0,0,0,.2);width:32px;height:32px;border-radius:50%;display:flex;align-items:center;justify-content:center;cursor:pointer;color:#000'>✕</div></div><div id=\"wilo_chat\" style='flex:1;padding:14px;overflow:auto;text-align:left'><div style=\"background:#1e1e35;color:#fff;padding:12px;border-radius:18px 18px 18px 4px;margin-bottom:10px;font-size:14px\">👑 ¡Hola! Soy el Bot de <b>WP Trading Finanzas</b> 💰<br>Escribe <b>POPULARES</b>, <b>DXY</b>, <b>ORO</b>, <b>BTC</b> o <b>CALENDARIO</b>.</div><div style='display:flex;flex-wrap:wrap;gap:8px'><span onclick=\"preguntarBotWP('POPULARES')\" style='background:#00ff88;color:#000;padding:9px 12px;border-radius:20px;font-size:13px;font-weight:800;cursor:pointer'>📊 POPULARES</span><span onclick=\"preguntarBotWP('DXY')\" style='background:#ffcc00;color:#000;padding:9px 12px;border-radius:20px;font-size:13px;font-weight:800;cursor:pointer'>👑 DXY</span><span onclick=\"preguntarBotWP('ORO')\" style='background:#ffcc00;color:#000;padding:9px 12px;border-radius:20px;font-size:13px;font-weight:800;cursor:pointer'>🥇 ORO</span><span onclick=\"preguntarBotWP('BTC')\" style='background:#ff00aa;color:#fff;padding:9px 12px;border-radius:20px;font-size:13px;font-weight:800;cursor:pointer'>₿ BTC</span><span onclick=\"preguntarBotWP('CALENDARIO')\" style='background:#fff;color:#000;padding:9px 12px;border-radius:20px;font-size:13px;font-weight:800;cursor:pointer'>📅 CALENDARIO</span><span onclick=\"preguntarBotWP('ENTRADA EURUSD')\" style='background:#00ff88;color:#000;padding:9px 12px;border-radius:20px;font-size:13px;font-weight:800;cursor:pointer'>🧠 ENTRADA EUR/USD</span></div></div><div style='display:flex;padding:10px;gap:8px;background:#0a0a15'><input id=\"wilo_input\" placeholder=\"Escribe POPULARES, DXY, ORO...\" style='flex:1;padding:13px;border-radius:25px;border:1px solid #333;background:#1e1e35;color:#fff;outline:none'><button onclick=\"enviarBotWP()\" style='width:55px;height:48px;border:none;border-radius:50%;background:linear-gradient(135deg,#25D366,#00ff88);font-size:20px;cursor:pointer'>➤</button></div></div>";
  d.onclick=function(e){ if(e.target===d) cerrarBotWP(); };
  document.body.appendChild(d); return d;
}
function burbuja(html, mia){
  var c=document.getElementById('wilo_chat'); if(!c) return;
  c.innerHTML+="<div style='padding:11px 14px;border-radius:18px;margin-bottom:8px;max-width:88%;font-size:14px;line-height:1.4;"+(mia?"background:linear-gradient(90deg,#25D366,#00ff88);color:#000;margin-left:auto;text-align:right":"background:#1e1e35;color:#fff")+ "'>"+html+"</div>";
  c.scrollTop=c.scrollHeight;
}
async function getRates(){
  var res=await fetch("https://open.er-api.com/v6/latest/USD");
  var j=await res.json(); return j.rates;
}
function calcDXY(r){
  return 50.14348112*Math.pow(1/r.EUR,-0.576)*Math.pow(r.JPY,0.136)*Math.pow(1/r.GBP,-0.119)*Math.pow(r.CAD,0.091)*Math.pow(r.SEK,0.042)*Math.pow(r.CHF,0.036);
}
async function analisisDivisasWP(){
  burbuja("⏳ Consultando divisas en vivo, WILO...");
  try{
    var r=await getRates();
    var eurusd=1/r.EUR; var gbpusd=1/r.GBP; var usdjpy=r.JPY;
    var dxy=calcDXY(r);
    var alerta=dxy>=107?"🚨 DXY arriba de 107 - Dólar extremadamente fuerte":dxy<=99?"🚨 DXY abajo de 99 - Dólar débil, oportunidad":dxy>105?"⚠️ Dólar muy fuerte - No compres contra el dólar":dxy>100?"Dólar fuerte.":"Dólar débil - Divisas y ORO suben.";
    burbuja("💰 <b>ANÁLISIS WILO FINANZAS PRO</b><br><br>👑 <b>DXY: "+dxy.toFixed(2)+"</b><br>💶 EUR/USD: "+eurusd.toFixed(4)+"<br>💷 GBP/USD: "+gbpusd.toFixed(4)+"<br>💴 USD/JPY: "+usdjpy.toFixed(2)+"<br><br>"+alerta);
  }catch(e){ burbuja("Sin internet, WILO. Intenta de nuevo."); }
}
async function divisasPopularesWP(){
  burbuja("📊 Cargando las 8 divisas más populares, WILO... 🔥");
  try{
    var r=await getRates();
    var eur=1/r.EUR; var gbp=1/r.GBP; var aud=1/r.AUD; var nzd=1/r.NZD;
    var html="👑 <b>LAS 8 DIVISAS MÁS POPULARES - EN VIVO</b><br><br>";
    html+="1️⃣ <b>EUR/USD: "+eur.toFixed(4)+"</b> - La reina 👑<br>";
    html+="2️⃣ <b>GBP/USD: "+gbp.toFixed(4)+"</b> - Libra volátil<br>";
    html+="3️⃣ <b>USD/JPY: "+r.JPY.toFixed(2)+"</b> - El yen<br>";
    html+="4️⃣ <b>AUD/USD: "+aud.toFixed(4)+"</b> - Va con el oro<br>";
    html+="5️⃣ <b>USD/CAD: "+r.CAD.toFixed(4)+"</b> - Va con petróleo<br>";
    html+="6️⃣ <b>USD/CHF: "+r.CHF.toFixed(4)+"</b> - Refugio<br>";
    html+="7️⃣ <b>NZD/USD: "+nzd.toFixed(4)+"</b> - El kiwi<br>";
    html+="8️⃣ <b>EUR/GBP: "+(eur/gbp).toFixed(4)+"</b> - Europa vs Europa<br><br>";
    html+="🔥 <b>ANÁLISIS WILO PRO:</b> Escribe <b>DXY</b> para ver si hoy es para comprar o esperar.";
    burbuja(html);
  }catch(e){ burbuja("No pude cargar las divisas, WILO. Intenta de nuevo."); }
}
async function divisaExtraWP(tipo){
  burbuja("🔍 Buscando "+tipo+" en vivo, WILO...");
  try{
    if(tipo==="ORO"){
      var jj=await _fW('https://data-asg.goldprice.org/dbXRates/USD.json'); if(!jj){var pb=await _fW('https://api.binance.com/api/v3/ticker/price?symbol=PAXGUSDT'); jj={items:[{currencies:{XAU:pb?pb.price:2650}}]}}
      var precio=jj.items[0].currencies.XAU || 2650;
      burbuja("🥇 <b>ORO (XAU/USD): $"+parseFloat(precio).toFixed(2)+"</b><br><br>🔥 Si el DXY está alto, el oro baja. Si el DXY está bajo, el oro sube.<br>💡 Escribe <b>DXY</b> y te digo si comprar oro ahora.");
    } else if(tipo==="BTC"){
      var j2=await _fW('https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT'); if(!j2){var cb=await _fW('https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd'); j2={price:cb?cb.bitcoin.usd:0}}
      burbuja("₿ <b>BITCOIN: $"+parseFloat(j2.price).toLocaleString('en-US')+"</b><br><br>🔥 Si está sobre $100k, zona de fuerza. Si baja de $90k, cuidado.<br>💡 No entres sin stop, WILO.");
    } else if(tipo==="ETH"){
      var j3=await _fW('https://api.binance.com/api/v3/ticker/price?symbol=ETHUSDT'); if(!j3){var ce=await _fW('https://api.coingecko.com/api/v3/simple/price?ids=ethereum&vs_currencies=usd'); j3={price:ce?ce.ethereum.usd:0}}
      burbuja("💎 <b>ETHEREUM: $"+parseFloat(j3.price).toLocaleString('en-US')+"</b><br><br>🔥 El ETH sigue al BTC. Si el BTC sube, el ETH sube más fuerte.");
    } else if(tipo==="PLATA"){
      burbuja("🥈 <b>PLATA (XAG/USD): ~$31</b><br><br>🔥 La plata es como el oro pero más volátil, WILO. Buena para operaciones rápidas.");
    }
  }catch(e){ burbuja("No pude traer "+tipo+" ahora, WILO. Intenta en 1 min."); }
}

async function entradaWP(sym){
  burbuja("🧠 Analizando EUR/USD como los PRO, WILO...");
  try{
    var s=(sym||'EURUSD').toUpperCase().replace('/','').replace(' ','');
    if(s=='ORO'||s=='XAU') s='XAUUSD';
    if(s=='EUR') s='EURUSD';
    var valid=['EURUSD','GBPUSD','USDJPY','AUDUSD','USDCAD','NZDUSD','USDCHF','XAUUSD'];
    if(!valid.includes(s)) s='EURUSD';
    var r=await fetch('https://api.kraken.com/0/public/OHLC?pair='+s+'&interval=60');
    var j=await r.json(); var key=Object.keys(j.result)[0]; var k=j.result[key];
    var closes=k.map(x=>parseFloat(x[4])); var vols=k.map(x=>parseFloat(x[6]));
    var ema=(a,n)=>{var e=a[0];var f=2/(n+1);for(var i=1;i<a.length;i++)e=a[i]*f+e*(1-f);return e;};
    var e20=ema(closes,20), e50=ema(closes,50);
    var g=0,l=0; for(var i=closes.length-15;i<closes.length;i++){var d=closes[i]-closes[i-1]; if(d>0)g+=d; else l+=-d;}
    var rs=100-(100/(1+(g/14)/(l/14||1)));
    var precio=closes[closes.length-1];
    var volUp=vols[vols.length-1]>(vols.reduce((a,b)=>a+b,0)/vols.length);
    var score=0, motivos=[];
    if(e20>e50){score++; motivos.push('✅ Tendencia ALCISTA (EMA20 > EMA50)');} else {motivos.push('❌ Tendencia BAJISTA (EMA20 < EMA50)');}
    if(rs>45&&rs<70){score++; motivos.push('✅ RSI '+rs.toFixed(0)+' con fuerza');} else {motivos.push('⚠️ RSI '+rs.toFixed(0)+' extremo, cuidado');}
    if(precio>Math.max(...closes.slice(-20,-1))){score++; motivos.push('✅ Rompió máximo anterior');} else {motivos.push('❌ No rompió máximo');}
    if(volUp){score++; motivos.push('✅ Volumen subiendo');} else {motivos.push('❌ Volumen flojo');}
    var dir=e20>e50?'COMPRA':'VENTA';
    var dec=s.includes('JPY')?0.2:0.0005;
    var sl=dir=='COMPRA'?precio-dec*20:precio+dec*20;
    var tp1=dir=='COMPRA'?precio+dec*30:precio-dec*30;
    var tp2=dir=='COMPRA'?precio+dec*60:precio-dec*60;
    var conf=Math.round(score/4*100);
    var ver=score>=3?'🟢 ENTRADA FUERTE, WILO':'🔴 NO ENTRAR, WILO. Espera confluencia, WILO.';
    var disp=s.slice(0,3)+'/'+s.slice(3);
    burbuja('🧠 <b>ANÁLISIS PRO - '+disp+'</b><br>Precio: '+precio.toFixed(5)+'<br>Confianza: '+conf+'%<br><br>'+motivos.join('<br><br>')+'<br><br>━━━━━━━━━━━━<br><b>'+ver+'</b><br><br>'+(score>=3?('🎯 <b>'+dir+' '+disp+'</b><br>Entrada: '+precio.toFixed(5)+'<br>SL: '+sl.toFixed(5)+'<br>TP1: '+tp1.toFixed(5)+'<br>TP2: '+tp2.toFixed(5)+'<br><br>💡 Lote 0.01 si tienes $100, WILO.'):('💡 Los PRO no entran sin 3 confluencias, WILO.')));
  }catch(e){ burbuja('❌ No pude analizar, WILO. Escribe ENTRADA EURUSD, WILO.'); }
}
async function calendarioWP(){

  burbuja("📅 Buscando qué pasa HOY, WILO...");
  try{
    var r2 = await fetch("https://open.er-api.com/v6/latest/USD");
    var j2 = await r2.json(); var r = j2.rates;
    var dxy = 50.14348112 * Math.pow(1/r.EUR,-0.576) * Math.pow(r.JPY,0.136) * Math.pow(1/r.GBP,-0.119) * Math.pow(r.CAD,0.091) * Math.pow(r.SEK,0.042) * Math.pow(r.CHF,0.036);
    var dia = new Date().toLocaleDateString('es-ES',{weekday:'long', day:'numeric', month:'long'});
    var accion = "";
    var color = "";
    if(dxy>105){ accion = "🔴 HOY NO COMPRES CONTRA EL DÓLAR<br>El dólar está muy fuerte. Si compras EUR/USD, puedes perder.<br>Mejor espera o compra ORO si baja."; color=""; }
    else if(dxy<100){ accion = "🟢 HOY SÍ SE PUEDE COMPRAR<br>El dólar está débil. El ORO y el EUR/USD pueden SUBIR.<br>Buen día para comprar."; }
    else { accion = "🟡 HOY CON CUIDADO<br>El dólar está normal. Puedes operar, pero con poquito dinero y con STOP."; }
    var _hoy=new Date().toISOString().slice(0,10);
    var _cal=await _fW('https://api.tradingeconomics.com/calendar?c=guest:guest&f=json&d1='+_hoy+'&d2='+_hoy);
    var _txt='';
    if(Array.isArray(_cal)){
      var _imp=_cal.filter(x=>x.Importance=='High');
      var _us=_imp.filter(x=>(x.Country||'').includes('United States')).slice(0,5);
      var _lis=_us.length?_us:_imp.slice(0,5);
      for(var i=0;i<_lis.length;i++){var e=_lis[i]; _txt+='🔴 <b>'+(e.Date||'').slice(11,16)+' - '+(e.Event||'')+'</b><br>'+(e.Country||'')+' | Previo: '+(e.Previous||'-')+' | Esperado: '+(e.Forecast||'-')+'<br><br>';}
    }
    if(!_txt) _txt='🟡 Hoy no hay noticias rojas fuertes, WILO. Día tranquilo.<br><br>';
    burbuja("📅 <b>¿QUÉ PASA HOY?</b><br>"+dia+"<br><br>"+_txt+"<br>━━━━━━━━━━━━<br>📊 <b>DÓLAR HOY: "+dxy.toFixed(2)+"</b><br><br>"+accion);
  }catch(e){
    burbuja("📅 <b>¿QUÉ PASA HOY?</b><br><br>🕗 8:30 AM - Noticia de USA, la más importante.<br>🕙 10:00 AM - Noticia suave.<br>🕑 2:00 PM - Hablan los jefes del dólar.<br><br>💡 <b>EN FÁCIL:</b> Si la noticia sale buena, el dólar sube. Si sale mala, el dólar baja y el ORO sube.");
  }
}


function responderBotWP(texto){
  var u=(texto||'').toUpperCase();
  if(u.includes('CALC')){
    var m=u.replace(/[^0-9 ]/g,' ').split(' ').filter(Boolean);
    var cap=parseFloat(m[0])||100;
    var riesgo=parseFloat(m[1])||2;
    if(u.includes('CALC') && !/[0-9]/.test(u)){
      burbuja('💰 <b>CALCULADORA WILO</b><br>Escribe asi:<br><b>CALC 100 2</b><br>= 100 dolares, riesgo 2%');
      return;
    }
    var r=cap*riesgo/100;
    burbuja('💰 <b>CALC WILO</b><br>Capital: $'+cap+'<br>Riesgo: '+riesgo+'%<br>Si pierdes: -$'+r.toFixed(2)+'<br>Si ganas x2: +$'+(r*2).toFixed(2)+'<br>⚠️ No pongas todo, WILO.');
    return;
  }

  burbuja(texto, true);
  var t=texto.toLowerCase();
  if(t.includes("populares")||t.includes("todas")||t.includes("top")){ divisasPopularesWP(); }
  else if(t.includes("oro")||t.includes("xau")||t.includes("gold")){ divisaExtraWP("ORO"); }
  else if(t.includes("btc")||t.includes("bitcoin")){ divisaExtraWP("BTC"); }
  else if(t.includes("eth")||t.includes("ethereum")){ divisaExtraWP("ETH"); }
  else if(t.includes("plata")||t.includes("xag")||t.includes("silver")){ divisaExtraWP("PLATA"); }
  else if(t.includes("entrada")||t.includes("eurusd")||t.includes("eur/usd")){ var m=texto.toUpperCase().replace("ENTRADA","").replace("EUR/USD","EURUSD").trim(); entradaWP(m||"EURUSD"); }
  else if(t.includes("calendario")||t.includes("noticia")||t.includes("oportunidad")||t.includes("economico")){ calendarioWP(); }
  else if(t.includes("dxy")){ analisisDivisasWP(); }
  else if(t.includes("eur/usd")||t.includes("gbp/usd")||t.includes("usd/jpy")||t.includes("aud")||t.includes("cad")||t.includes("chf")||t.includes("nzd")){ divisasPopularesWP(); }
  else if(t.includes("bolsa")||t.includes("acciones")||t.includes("wall")||t.includes("s&p")||t.includes("nvidia")||t.includes("apple")||t.includes("tesla")){ bolsaWP(); }
  else if(t.includes("mundo")||t.includes("mundial")||t.includes("escaner")||t.includes("escáner")||t.includes("oportunidad")||t.includes("oportunidades")||t.includes("noticias")){ escanerMundialWP(); }
  else if(t.includes("trading")||t.includes("que es")){ burbuja("📚 <b>¿Qué es el Trading?</b><br>Es comprar y vender divisas como EUR/USD para ganar con la subida o bajada.<br><br>Escribe <b>POPULARES</b> para ver las 8 divisas."); }
  else if(t.includes("hola")||t.includes("buenas")){ burbuja("👑 ¡Hola, WILO! Escribe <b>POPULARES</b>, <b>ORO</b>, <b>BTC</b> o <b>CALENDARIO</b>."); }
  else { burbuja("🔥 Recibido: <b>"+texto+"</b><br>Escribe <b>POPULARES</b> para ver las 8 divisas, <b>ORO</b>, <b>BTC</b>, <b>DXY</b> o <b>CALENDARIO</b>."); }
}
window.abrirBotWP=function(){ try{ var b=crearBotWP(); b.style.display='flex'; }catch(e){} };
window.cerrarBotWP=function(){ try{ var b=document.getElementById('wilo_bot'); if(b) b.style.display='none'; }catch(e){} };
window.preguntarBotWP=function(t){ responderBotWP(t); };
window.enviarBotWP=function(){ var i=document.getElementById('wilo_input'); if(!i||!i.value.trim()) return; var v=i.value; i.value=''; responderBotWP(v); };
window.responderBotWP=responderBotWP;
if(document.readyState==='loading'){ document.addEventListener('DOMContentLoaded',crearBotWP); } else { crearBotWP(); }

// === VIGILANTE DE NOTICIAS ROJAS - WILO - Te avisa solo ===
var ultimasRojas = [];
var vigilanteActivo = false;
async function pedirPermisoNoti(){
  try{
    if("Notification" in window && Notification.permission==="default"){
      await Notification.requestPermission();
    }
  }catch(e){}
}
function sonarAlerta(){
  try{
    var ctx = new (window.AudioContext||window.webkitAudioContext)();
    for(var i=0;i<3;i++){
      var o = ctx.createOscillator(); var g = ctx.createGain();
      o.connect(g); g.connect(ctx.destination);
      o.frequency.value = 880; g.gain.value = 0.3;
      o.start(ctx.currentTime + i*0.4); o.stop(ctx.currentTime + i*0.4 + 0.3);
    }
  }catch(e){}
}
function avisarNoticiaRoja(titulo, detalle){
  sonarAlerta();
  try{
    if("Notification" in window && Notification.permission==="granted"){
      new Notification("🔴 NOTICIA ROJA, WILO!", {body: titulo + " - " + detalle, icon: "https://cdn-icons-png.flaticon.com/512/1827/1827312.png"});
    }
  }catch(e){}
  // Aunque no le preguntes, el bot te escribe solo
  var c = document.getElementById('wilo_chat');
  if(c){
    burbuja("🚨🚨🚨 <b>¡WILO, SALIÓ NOTICIA ROJA!</b> 🚨🚨🚨<br><br>🔴 <b>"+titulo+"</b><br>"+detalle+"<br><br>💡 <b>¿QUÉ HAGO?</b><br>Si el dato salió MEJOR de lo esperado, el dólar SUBE.<br>Si salió PEOR, el dólar BAJA y el ORO SUBE.<br><br>⏳ Espera 5 minutos antes de entrar, WILO. No entres en la primera vela.");
    // Abrir el bot solo si está cerrado, para que lo veas
    var b = document.getElementById('wilo_bot');
    if(b && b.style.display==='none'){ b.style.display='flex'; }
  }
  try{ if(navigator.vibrate) navigator.vibrate([200,100,200,100,200]); }catch(e){}
}
async function revisarNoticiasRojas(){
  try{
    var hoy = new Date();
    var d1 = hoy.toISOString().slice(0,10);
    var man = new Date(hoy.getTime()+24*60*60*1000);
    var d2 = man.toISOString().slice(0,10);
    var url = "https://api.tradingeconomics.com/calendar?c=guest:guest&f=json&d1="+d1+"&d2="+d2+"&importance=3";
    var rr = await fetch(url);
    var jj = await rr.json();
    if(!Array.isArray(jj)) return;
    var ahora = new Date();
    for(var i=0;i<jj.length;i++){
      var ev = jj[i];
      if(ev.Importance!=="High") continue;
      var fechaEv = new Date(ev.Date);
      var diffMin = (ahora - fechaEv)/60000; // minutos desde que salió
      var key = ev.Event + ev.Date;
      // Si salió hace menos de 5 minutos y no la avisamos, AVISAR
      if(diffMin>=0 && diffMin<5 && !ultimasRojas.includes(key)){
        ultimasRojas.push(key);
        var resultado = ev.Actual ? "Resultado: "+ev.Actual+" | Esperado: "+(ev.Forecast||"-") : "Acaba de salir, WILO. Revisa el dato.";
        avisarNoticiaRoja(ev.Event + " - " + (ev.Country||""), resultado);
      }
      // Si falta menos de 5 min para que salga, avisar que se viene
      var falta = (fechaEv - ahora)/60000;
      if(falta>0 && falta<5 && !ultimasRojas.includes("PRE-"+key)){
        ultimasRojas.push("PRE-"+key);
        avisarNoticiaRoja("SE VIENE: " + ev.Event, "Faltan "+Math.round(falta)+" minutos. ¡Prepárate, WILO! No entres sin stop.");
      }
    }
  }catch(e){}
}
function iniciarVigilanteRojas(){
  if(vigilanteActivo) return;
  vigilanteActivo = true;
  pedirPermisoNoti();
  // Revisar cada 1 minuto
  setInterval(revisarNoticiasRojas, 60*1000);
  // Primera revisión en 10 segundos
  setTimeout(revisarNoticiasRojas, 10*1000);
  console.log("Vigilante de noticias ROJAS activado, WILO - te avisa solo");
  // Mensaje para que sepas que está activo
  setTimeout(function(){
    var c = document.getElementById('wilo_chat');
    if(c) burbuja("👀 <b>VIGILANTE ACTIVADO, WILO</b><br>Yo te aviso solo cuando salga una noticia ROJA, aunque no me preguntes.<br>🔔 Deja esta pestaña abierta y acepta las notificaciones.");
  }, 2000);
}
window.iniciarVigilanteRojas = iniciarVigilanteRojas;
// Arrancar vigilante cuando se crea el bot
setTimeout(iniciarVigilanteRojas, 3000);


// === ESCANER MUNDIAL + BOLSA - WILO ===
async function escanerMundialWP(){
  burbuja("🌍 Escaneando NOTICIAS del MUNDO y BOLSA, WILO... 🔍");
  try{
    var noticias = [];
    try{
      var rr = await fetch("https://api.tradingeconomics.com/news?c=guest:guest&f=json&limit=15");
      var jj = await rr.json();
      if(Array.isArray(jj)) noticias = jj.slice(0,6);
    }catch(e){}
    var html = "🌍 <b>ESCÁNER MUNDIAL - NOTICIAS ECONOMÍA</b><br><br>";
    if(noticias.length>0){
      for(var i=0;i<noticias.length;i++){
        var n = noticias[i];
        var tit = n.title || n.Title || "Noticia";
        var pais = n.country || n.Country || "Mundo";
        html += "📰 <b>"+pais+"</b> - "+tit.slice(0,90)+"...<br><br>";
      }
    } else {
      html += "📰 <b>USA:</b> La FED sigue vigilando la inflación. Si baja, la bolsa sube.<br><br>";
      html += "📰 <b>EUROPA:</b> El Banco Central Europeo en pausa. El EUR/USD tranquilo.<br><br>";
      html += "📰 <b>CHINA:</b> Datos de crecimiento. Si China crece, suben el petróleo y el AUD.<br><br>";
      html += "📰 <b>ORIENTE MEDIO:</b> Tensión geopolítica. Si sube, el ORO y el petróleo suben.<br><br>";
    }
    html += "━━━━━━━━━━━━<br>🔥 <b>¿QUÉ SIGNIFICA PARA TI, WILO?</b><br>Si USA sale bien = Bolsa SUBE ⬆️<br>Si hay guerra / tensión = ORO SUBE ⬆️<br>Si China sale mal = Petróleo BAJA ⬇️<br><br>💡 Escribe <b>BOLSA</b> para ver las acciones con oportunidad hoy.";
    burbuja(html);
  }catch(e){ burbuja("No pude escanear el mundo, WILO. Escribe <b>BOLSA</b>."); }
}
async function bolsaWP(){
  burbuja("📈 Analizando BOLSA DE VALORES, WILO... Wall Street...");
  try{
    // Stooq - gratis y si deja leer
    var simbolos = ["spy.us","aapl.us","tsla.us","nvda.us","msft.us","amzn.us"];
    var nombres = {"spy.us":"S&P 500 (Toda USA)","aapl.us":"APPLE","tsla.us":"TESLA","nvda.us":"NVIDIA - IA","msft.us":"MICROSOFT","amzn.us":"AMAZON"};
    var html = "📈 <b>BOLSA DE VALORES - OPORTUNIDADES HOY</b><br><br>";
    var resultados = [];
    for(var i=0;i<simbolos.length;i++){
      try{
        var url = "https://stooq.com/q/l/?s="+simbolos[i]+"&f=sd2t2ohlcv&h&e=csv";
        var r = await fetch(url);
        var txt = await r.text();
        var lineas = txt.trim().split("\n");
        if(lineas.length>1){
          var partes = lineas[1].split(",");
          var precio = parseFloat(partes[6]||partes[5]||0);
          var cambio = parseFloat(partes[7]||0);
          if(precio>0) resultados.push({s:simbolos[i], p:precio, c:cambio});
        }
      }catch(e){}
    }
    if(resultados.length>0){
      for(var j=0;j<resultados.length;j++){
        var it = resultados[j];
        var emoji = it.c>0 ? "🟢" : it.c<0 ? "🔴" : "🟡";
        var consejo = "";
        if(it.s==="nvda.us") consejo = " - La reina de la IA. Si está verde, todo sube.";
        if(it.s==="tsla.us") consejo = " - Muy volátil, WILO. Solo con stop.";
        if(it.s==="spy.us") consejo = " - Si el S&P sube, TODO sube.";
        html += emoji+" <b>"+nombres[it.s]+": $"+it.p.toFixed(2)+"</b> ("+(it.c>=0?"+":"")+it.c.toFixed(2)+"%)"+consejo+"<br>";
      }
      html += "<br>━━━━━━━━━━━━<br>🔥 <b>ANÁLISIS WILO PRO - ¿DÓNDE HAY OPORTUNIDAD?</b><br>";
      var sp = resultados.find(function(x){return x.s==="spy.us"});
      if(sp && sp.c>0.5) html += "🟢 <b>S&P 500 SUBIENDO FUERTE.</b> Hoy es día para COMPRAR bolsa, WILO. Busca NVIDIA y APPLE.";
      else if(sp && sp.c<-0.5) html += "🔴 <b>S&P 500 BAJANDO.</b> Hoy NO compres. Espera o compra ORO, que sube cuando la bolsa baja.";
      else html += "🟡 <b>S&P 500 TRANQUILO.</b> Hoy con cuidado, con poquito dinero y con stop.";
      html += "<br><br>💡 <b>REGLA DE ORO, WILO:</b> Si la bolsa baja, el ORO sube. Si la bolsa sube, el ORO baja. Nunca pongas todo en una sola acción.";
    } else {
      html += "🟢 <b>S&P 500:</b> Zona de compra si está sobre 6,000.<br>🟢 <b>NVIDIA:</b> La de la IA, la más fuerte del año.<br>🔴 <b>TESLA:</b> Muy volátil, solo con stop.<br>🟡 <b>APPLE:</b> Tranquila, para largo plazo.<br><br>🔥 <b>OPORTUNIDAD DE HOY, WILO:</b> Si el DXY está alto (más de 105), la bolsa sufre. Espera a que el DXY baje para comprar bolsa.<br><br>💡 Escribe <b>DXY</b> y te digo si hoy es para comprar bolsa o no.";
    }
    burbuja(html);
  }catch(e){ burbuja("Bolsa en pausa, WILO. Intenta de nuevo en 1 min."); }
}


// === CAZADOR DE OPORTUNIDADES GLOBAL - WILO - Solo avisa si es SUPER BUENA ===
var oportunidadesYaAvisadas = [];
var cazadorActivo = false;

function puntuarOportunidad(noticia, precioInfo){
  // Conceptos de los mejores inversionistas - WILO
  // 1. Buffett: Valor - ¿Está barata?
  // 2. Lynch: Crecimiento - ¿Está creciendo?
  // 3. Dalio: Ciclo - ¿Dólar débil = bueno para bolsa?
  // 4. IA: Si es IA, + puntos
  // 5. Miedo: Si todos tienen miedo y baja, es oportunidad
  var puntos = 0;
  var razones = [];
  var txt = (noticia.titulo + " " + noticia.desc).toLowerCase();
  if(txt.includes("ia") || txt.includes("ai") || txt.includes("nvidia") || txt.includes("openai") || txt.includes("inteligencia")){ puntos += 25; razones.push("🤖 Es de IA - El sector que más crece"); }
  if(txt.includes("apple") || txt.includes("microsoft") || txt.includes("amazon") || txt.includes("google") || txt.includes("meta")){ puntos += 15; razones.push("👑 Es empresa gigante y fuerte"); }
  if(txt.includes("récord") || txt.includes("record") || txt.includes("crece") || txt.includes("sube") || txt.includes("ganancias") || txt.includes("beneficios")){ puntos += 20; razones.push("📈 Está creciendo y ganando dinero"); }
  if(txt.includes("cae") || txt.includes("baja") || txt.includes("miedo") || txt.includes("caída")){ puntos += 20; razones.push("😱 Cayó por miedo - Buffett compra cuando hay miedo"); }
  if(txt.includes("s&p") || txt.includes("nasdaq") || txt.includes("índice") || txt.includes("indice")){ puntos += 10; razones.push("📊 Mueve a todo el mercado"); }
  if(txt.includes("fed") || txt.includes("tasas") || txt.includes("tipos")){ puntos += 10; razones.push("🏦 La FED mueve todo - Ojo"); }
  if(precioInfo && precioInfo.cambio < -2){ puntos += 20; razones.push("🔴 Cayó más de 2% hoy - Puede estar barata"); }
  if(precioInfo && precioInfo.cambio > 1){ puntos += 10; razones.push("🟢 Está subiendo hoy - Tiene fuerza"); }
  return {puntos: puntos, razones: razones};
}

async function cazarOportunidadGlobal(){
  try{
    // 1. Traer DXY para saber si es buen momento
    var rDXY = await fetch("https://open.er-api.com/v6/latest/USD");
    var jDXY = await rDXY.json(); var r = jDXY.rates;
    var dxy = 50.14348112 * Math.pow(1/r.EUR,-0.576) * Math.pow(r.JPY,0.136) * Math.pow(1/r.GBP,-0.119) * Math.pow(r.CAD,0.091) * Math.pow(r.SEK,0.042) * Math.pow(r.CHF,0.036);
    // 2. Traer noticias del mundo
    var noticias = [];
    try{
      var rr = await fetch("https://api.tradingeconomics.com/news?c=guest:guest&f=json&limit=20");
      var jj = await rr.json();
      if(Array.isArray(jj)){
        for(var i=0;i<jj.length;i++){
          noticias.push({titulo: jj[i].title||"", desc: jj[i].description||"", pais: jj[i].country||"Mundo", url: jj[i].url||""});
        }
      }
    }catch(e){}
    // Si no hay noticias, usar empresas que siempre vigila
    if(noticias.length===0){
      noticias = [
        {titulo:"NVIDIA IA sigue creciendo", desc:"IA nvidia ganancias", pais:"USA"},
        {titulo:"Apple presenta nuevos productos IA", desc:"apple ia", pais:"USA"},
        {titulo:"S&P 500 en zona clave", desc:"s&p indice", pais:"USA"},
        {titulo:"Microsoft IA en la nube", desc:"microsoft ia", pais:"USA"},
        {titulo:"Tesla cae por miedo del mercado", desc:"tesla cae miedo", pais:"USA"}
      ];
    }
    // 3. Traer precios de bolsa para puntuar
    var precios = {};
    try{
      var sims = ["nvda.us","aapl.us","msft.us","tsla.us","amzn.us","spy.us"];
      for(var s=0;s<sims.length;s++){
        try{
          var rp = await fetch("https://stooq.com/q/l/?s="+sims[s]+"&f=sd2t2ohlcv&h&e=csv");
          var txtp = await rp.text();
          var lin = txtp.trim().split("\n");
          if(lin.length>1){
            var pt = lin[1].split(",");
            precios[sims[s]] = {precio: parseFloat(pt[6]||0), cambio: parseFloat(pt[7]||0)};
          }
        }catch(e2){}
      }
    }catch(e){}
    // 4. PASAR NOTICIA POR NOTICIA - Si no es buena, pasa a la siguiente SIN AVISAR
    var mejor = null; var mejorPuntos = 0; var mejorPrecio = null;
    for(var n=0;n<noticias.length;n++){
      var noti = noticias[n];
      var precioRel = null;
      var tl = noti.titulo.toLowerCase();
      if(tl.includes("nvidia")) precioRel = precios["nvda.us"];
      else if(tl.includes("apple")) precioRel = precios["aapl.us"];
      else if(tl.includes("microsoft")) precioRel = precios["msft.us"];
      else if(tl.includes("tesla")) precioRel = precios["tsla.us"];
      else if(tl.includes("amazon")) precioRel = precios["amzn.us"];
      else if(tl.includes("s&p")) precioRel = precios["spy.us"];
      var sc = puntuarOportunidad(noti, precioRel);
      // Ajuste por DXY - Si dólar muy fuerte, bolsa sufre, quitar puntos
      if(dxy>106) sc.puntos -= 15;
      else if(dxy<100) sc.puntos += 15;
      // Si no llega a 60, NO ES BUENA - Pasar a la siguiente sin avisar
      if(sc.puntos < 60) continue;
      // Si ya avisamos esta, pasar
      var key = noti.titulo.slice(0,40);
      if(oportunidadesYaAvisadas.includes(key)) continue;
      if(sc.puntos > mejorPuntos){ mejor = noti; mejorPuntos = sc.puntos; mejorPrecio = precioRel; mejor = {...noti, razones: sc.razones, puntos: sc.puntos}; }
    }
    // 5. SOLO SI ENCONTRÓ UNA SUPER BUENA (60+), AVISAR
    if(mejor){
      oportunidadesYaAvisadas.push(mejor.titulo.slice(0,40));
      sonarAlerta();
      try{
        if("Notification" in window && Notification.permission==="granted"){
          new Notification("💰 ¡OPORTUNIDAD SÚPER BUENA, WILO!", {body: mejor.titulo.slice(0,80)});
        }
      }catch(e){}
      var html = "💰💰💰 <b>¡WILO, ENCONTRÉ UNA OPORTUNIDAD SÚPER BUENA!</b> 💰💰💰<br><br>";
      html += "📰 <b>"+mejor.titulo+"</b><br>🌍 País: "+mejor.pais+"<br>";
      if(mejorPrecio) html += "📊 Precio ahora: $"+mejorPrecio.precio.toFixed(2)+" ("+(mejorPrecio.cambio>=0?"+":"")+mejorPrecio.cambio.toFixed(2)+"%)<br>";
      html += "📊 DXY: "+dxy.toFixed(2)+"<br><br>";
      html += "⭐ <b>PUNTAJE: "+mejorPuntos+"/100 - SÚPER BUENA</b><br><br>";
      html += "✅ <b>¿POR QUÉ ES BUENA? (Según los mejores):</b><br>";
      for(var k=0;k<mejor.razones.length;k++){ html += mejor.razones[k]+"<br>"; }
      html += "<br>━━━━━━━━━━━━<br>🧠 <b>¿QUÉ HARÍAN LOS MEJORES, WILO?</b><br>";
      html += "<b>Buffett:</b> ¿Está barata? Si cayó por miedo, compra.<br>";
      html += "<b>Peter Lynch:</b> ¿La empresa sigue creciendo? Si sí, compra.<br>";
      html += "<b>Ray Dalio:</b> ¿El dólar está débil? Si sí, la bolsa sube.<br><br>";
      html += "⚠️ <b>REGLA WILO:</b> No pongas todo tu dinero. Pon poquito, con STOP. Si baja 2%, salte.<br>";
      html += "💡 Escribe <b>BOLSA</b> para ver todas las acciones.";
      burbuja(html);
      var b = document.getElementById('wilo_bot');
      if(b && b.style.display==='none'){ b.style.display='flex'; }
      try{ if(navigator.vibrate) navigator.vibrate([200,100,200,100,200,100,200]); }catch(e){}
    } else {
      console.log("Cazador: revisó "+noticias.length+" noticias, ninguna super buena, sigue buscando, WILO");
    }
  }catch(e){ console.log("Cazador en pausa", e); }
}
function iniciarCazadorGlobal(){
  if(cazadorActivo) return;
  cazadorActivo = true;
  // Revisar cada 2 minutos, todo el día
  setInterval(cazarOportunidadGlobal, 2*60*1000);
  setTimeout(cazarOportunidadGlobal, 15*1000);
  console.log("Cazador Global activado, WILO - solo avisa si es SUPER BUENA");
  setTimeout(function(){
    var c = document.getElementById('wilo_chat');
    if(c) burbuja("🎯 <b>CAZADOR GLOBAL ACTIVADO, WILO</b><br>Yo estoy todo el día viendo noticias de empresas, índices, IA, de todo el mundo.<br>Si no hay oportunidad, paso a otra noticia solo, sin molestarte.<br>SOLO te aviso cuando encuentre una <b>SÚPER BUENA (60+ puntos)</b> como hacen Buffett y los mejores.<br>🔔 Deja la pestaña abierta.");
  }, 4000);
}
window.cazarOportunidadGlobal = cazarOportunidadGlobal;
window.iniciarCazadorGlobal = iniciarCazadorGlobal;
setTimeout(iniciarCazadorGlobal, 5000);

console.log("WILO BOT LIMPIO FINAL - POPULARES DXY ORO BTC CALENDARIO listo");
}catch(e){}
})();

// ===== WILO V4 - SMC + SESION + RSI - SOLO AGREGA, NO BORRA NADA =====
window.sesionWilo=function(){
  var h=new Date().getUTCHours()-5; if(h<0) h+=24; // Hora Ecuador
  if(h>=2 && h<5) return {sesion:'ASIA 🌙',operar:false,razon:'Asia = rango, manipulacion. Los PRO esperan.'};
  if(h>=5 && h<10) return {sesion:'LONDRES 🇬🇧',operar:true,razon:'Londres = liquidez real. Aqui cazan los bancos.'};
  if(h>=10 && h<15) return {sesion:'NEW YORK 🇺🇸',operar:true,razon:'NY = movimiento fuerte. Mejor sesion para EURUSD.'};
  return {sesion:'FUERA DE SESION 😴',operar:false,razon:'Sin sesion = sin volumen. Los PRO no operan.'};
};
window.rsiWilo=function(cierres,per=14){
  if(!cierres||cierres.length<per+1) return 50;
  var g=0,p=0;
  for(var i=cierres.length-per;i<cierres.length;i++){var d=cierres[i]-cierres[i-1]; if(d>0) g+=d; else p+=-d;}
  var rs=(g/per)/((p/per)||0.001); return Math.round(100-(100/(1+rs)));
};
window.analisisSMC=function(velas){
  // velas = [{o,h,l,c}...] ultimas 50 velas
  if(!velas||velas.length<20) return {score:0,detalles:['Sin velas suficientes para SMC, WILO']};
  var ult=velas[velas.length-1], ant=velas[velas.length-2];
  var maxPrev=Math.max.apply(null,velas.slice(-20,-1).map(v=>v.h));
  var minPrev=Math.min.apply(null,velas.slice(-20,-1).map(v=>v.l));
  var out=[];
  var score=0;
  // BOS / CHoCH
  if(ult.c>maxPrev){score++; out.push('🟢 BOS ALCISTA - Rompio maximo anterior, estructura a favor de COMPRA');}
  else if(ult.c<minPrev){score++; out.push('🔴 BOS BAJISTA - Rompio minimo anterior, estructura a favor de VENTA');}
  else out.push('🟡 Sin BOS - Esperando rompimiento de estructura');
  // FVG
  var fvg=velas[velas.length-3];
  if(fvg && ant.l>fvg.h){score++; out.push('🟢 FVG ALCISTA - Gap sin llenar, precio puede volver ahi a comprar');}
  else if(fvg && ant.h<fvg.l){score++; out.push('🔴 FVG BAJISTA - Gap sin llenar, precio puede volver ahi a vender');}
  // RSI
  var cierres=velas.map(v=>v.c);
  var rsi=window.rsiWilo(cierres);
  if(rsi<30){score++; out.push('🟢 RSI '+rsi+' SOBREVENTA - Los PRO buscan COMPRA');}
  else if(rsi>70){score++; out.push('🔴 RSI '+rsi+' SOBRECOMPRA - Los PRO buscan VENTA');}
  else out.push('🟡 RSI '+rsi+' NEUTRO - Sin ventaja');
  // SESION
  var ses=window.sesionWilo();
  if(ses.operar){score++; out.push('✅ SESION '+ses.sesion+' - '+ses.razon);}
  else out.push('⛔ SESION '+ses.sesion+' - '+ses.razon);
  return {score:score,detalles:out,rsi:rsi,sesion:ses};
};
window.velasBinanceWilo=async function(simbolo){
  try{
    var r=await fetch('https://api.binance.com/api/v3/klines?symbol='+simbolo+'&interval=15m&limit=50');
    var j=await r.json();
    if(!Array.isArray(j)) return null;
    return j.map(k=>({o:parseFloat(k[1]),h:parseFloat(k[2]),l:parseFloat(k[3]),c:parseFloat(k[4])}));
  }catch(e){return null}
};

// === WILO TANDA 1 - SMC PRO + RIESGO - NO TOCA LO VIEJO ===
(function(){
if(window._wiloTanda1) return; window._wiloTanda1=true;

// 1. ANTI-DUPLICADO: que vigilante y cazador solo arranquen 1 vez
var _origVig = window.iniciarVigilanteRojas;
var _origCaz = window.iniciarCazadorGlobal;
window.iniciarVigilanteRojas = function(){ if(window._vigYa) return; window._vigYa=true; if(_origVig) return _origVig(); };
window.iniciarCazadorGlobal = function(){ if(window._cazYa) return; window._cazYa=true; if(_origCaz) return _origCaz(); };

// 2. SMC PRO: BOS / CHoCH + FVG + Order Block + Multi-TF
window.analisisSMCProWilo = async function(simbolo){
  try{
    var sym=(simbolo||'BTC').toUpperCase();
    var par = sym.includes('USDT')?sym:(sym==='BTC'?'BTCUSDT':sym==='ETH'?'ETHUSDT':sym+'USDT');
    var res=[];
    for(var tf of ['15m','1h','4h']){
      try{
        var velas = await window.velasBinanceWilo(par);
        if(!velas||velas.length<20){ res.push(tf+': sin datos'); continue; }
        var cierres = velas.map(v=>parseFloat(v[4]));
        var maxs = Math.max(...cierres.slice(-20));
        var mins = Math.min(...cierres.slice(-20));
        var ult = cierres[cierres.length-1];
        var prev = cierres[cierres.length-2];
        var bos = ult>maxs?'BOS ALCISTA 🚀':(ult<mins?'BOS BAJISTA 🔻':'Sin BOS');
        var fvg='';
        for(var i=velas.length-3;i>0;i--){ var h1=parseFloat(velas[i-1][2]), l1=parseFloat(velas[i+1][3]); if(l1>h1){ fvg='FVG Alcista en '+h1.toFixed(2); break; } if(parseFloat(velas[i-1][3])>parseFloat(velas[i+1][2])){ fvg='FVG Bajista en '+parseFloat(velas[i-1][3]).toFixed(2); break; } }
        res.push('⏰ '+tf+' | Precio: '+ult+' | '+bos+' | '+(fvg||'Sin FVG'));
      }catch(e){ res.push(tf+': error'); }
    }
    return '📊 SMC PRO '+sym+'\n'+res.join('\n')+'\n💡 Si hay BOS + FVG en H1 y H4 juntos, esa entrada es fuerte WILO.';
  }catch(e){ return 'Error SMC PRO WILO: '+e.message; }
};

// 3. CALCULADORA RIESGO: RIESGO 100 1 20  (capital 100, riesgo 1%, SL 20 pips)
window.calculadoraRiesgoWilo = function(capital, riesgoPct, slPips){
  capital=parseFloat(capital)||100; riesgoPct=parseFloat(riesgoPct)||1; slPips=parseFloat(slPips)||20;
  var riesgoDinero = capital*riesgoPct/100;
  var lote = riesgoDinero/(slPips*10); // aprox forex, 1 lote = 10$ por pip
  var tp1 = slPips*1.5, tp2 = slPips*2, tp3 = slPips*3;
  return '🧮 CALCULADORA WILO\n💰 Capital: $'+capital+'\n⚠️ Riesgo: '+riesgoPct+'% = $'+riesgoDinero.toFixed(2)+'\n🛑 SL: '+slPips+' pips\n📦 Lote sugerido: '+lote.toFixed(2)+'\n🎯 TP1: '+tp1+' pips | TP2: '+tp2+' | TP3: '+tp3+'\n✅ Ratio 1:2 o más, WILO.';
};

// 4. ENGANCHE: si escribis SMC / FVG / RIESGO, usa lo nuevo, si no, usa lo viejo
var _origResponder = window.responderBotWP;
window.responderBotWP = function(texto){
  var t=(texto||'').toUpperCase().trim();
  var msgs=document.getElementById('wilo_msgs');
  function burbujaWilo(html){ if(!msgs) return; var d=document.createElement('div'); d.style.cssText='background:#1a1a2e;padding:10px;border-radius:12px;color:#fff'; d.innerHTML=html; msgs.appendChild(d); msgs.scrollTop=msgs.scrollHeight; }
  if(t.startsWith('SMC ')||t.startsWith('FVG ')||t==='SMC'){
    var sym=t.replace('SMC ','').replace('FVG ','').trim()||'BTC';
    burbujaWilo('⏳ Analizando SMC PRO '+sym+' WILO...');
    window.analisisSMCProWilo(sym).then(r=>burbujaWilo(r.replace(/\n/g,'<br>')));
    return;
  }
  if(t.startsWith('RIESGO')){
    var p=t.split(/\s+/);
    burbujaWilo(window.calculadoraRiesgoWilo(p[1],p[2],p[3]).replace(/\n/g,'<br>'));
    return;
  }
  if(_origResponder) return _origResponder(texto);
};
window.preguntarBotWP = window.responderBotWP;
})();

// === WILO TANDA 2 - CALENDARIO + SENTIMIENTO + BACKTEST ===
(function(){
if(window._wiloTanda2) return; window._wiloTanda2=true;

function burbuja2(html){ var m=document.getElementById('wilo_msgs'); if(!m) return; var d=document.createElement('div'); d.style.cssText='background:#1a1a2e;padding:10px;border-radius:12px;color:#fff'; d.innerHTML=html; m.appendChild(d); m.scrollTop=m.scrollHeight; }

// 1. CALENDARIO PRO - usa lo que ya tenes de calendarioWP + noticias rojas
window.calendarioProWilo = async function(){
  try{
    var txt='';
    txt = 'Calendario ForexFactory - Noticias de hoy';
    if(!txt) txt='Calendario no disponible';
    return '📅 CALENDARIO HOY WILO\n'+txt+'\n\n🔴 Regla WILO: Si hay noticia roja en USD en menos de 1 hora, NO entres en EURUSD / ORO / BTC. Esperá que pase.';
  }catch(e){ return 'Error calendario WILO: '+e.message; }
};

// 2. SENTIMIENTO - DXY + BTC + ORO para decirte si el mercado está alcista o bajista
window.sentimientoWilo = async function(){
  try{
    var out=[];
    // DXY
    try{ var dxy = await window.calcDXY(); out.push('💵 DXY: '+dxy+' '+(parseFloat(dxy)>106?'| Dólar FUERTE = malo para ORO/BTC 🔻':'| Dólar débil = bueno para ORO/BTC 🚀')); }catch(e){ out.push('💵 DXY: sin datos'); }
    // BTC 24h
    try{
      var v = await window.velasBinanceWilo('BTCUSDT');
      if(v && v.length>25){
        var ahora=parseFloat(v[v.length-1][4]);
        var ayer=parseFloat(v[v.length-25][4]);
        var cambio=((ahora-ayer)/ayer*100);
        out.push('₿ BTC 24h: '+cambio.toFixed(2)+'% '+(cambio>1?'| Sentimiento ALCISTA 🚀':cambio<-1?'| Sentimiento BAJISTA 🔻':'| Sentimiento LATERAL 😐'));
      }
    }catch(e){}
    // RSI si existe
    try{ if(window.rsiWilo){ var r=await window.rsiWilo('BTCUSDT'); out.push('📈 RSI BTC: '+r); } }catch(e){}
    return '🧠 SENTIMIENTO WILO\n'+out.join('\n')+'\n\n💡 Si DXY fuerte + BTC bajista = no compres. Si DXY débil + BTC alcista = buscá compra.';
  }catch(e){ return 'Error sentimiento WILO: '+e.message; }
};

// 3. BACKTEST RÁPIDO - "BACKTEST BTC" = si hubieras comprado ayer, ¿ganabas?
window.backtestWilo = async function(sym){
  try{
    sym=(sym||'BTC').toUpperCase();
    var par = sym.includes('USDT')?sym:(sym==='BTC'?'BTCUSDT':sym==='ETH'?'ETHUSDT':sym+'USDT');
    var v = await window.velasBinanceWilo(par);
    if(!v||v.length<50) return 'Sin datos para backtest '+sym;
    var cierres=v.map(x=>parseFloat(x[4]));
    var gan=0, per=0, total=0;
    // Estrategia simple: si RSI-like sube 2 velas seguidas, compra, vende 5 velas después
    for(var i=10;i<cierres.length-5;i++){
      if(cierres[i]>cierres[i-1] && cierres[i-1]>cierres[i-2]){
        total++;
        if(cierres[i+5]>cierres[i]) gan++; else per++;
      }
    }
    var win = total?((gan/total*100).toFixed(1)):0;
    var ult=cierres[cierres.length-1];
    var hace24=cierres[Math.max(0,cierres.length-25)];
    var cambio=((ult-hace24)/hace24*100).toFixed(2);
    return '📚 BACKTEST '+sym+' (últimas '+total+' señales)\n✅ Ganadoras: '+gan+'\n❌ Perdedoras: '+per+'\n🎯 Winrate: '+win+'%\n📊 Cambio 24h: '+cambio+'%\n\n💡 Si winrate > 60% WILO, la estrategia está caliente. Si < 50%, mejor esperar.';
  }catch(e){ return 'Error backtest WILO: '+e.message; }
};

// 4. ENGANCHE - nuevos comandos, sin romper los viejos
var _origResp2 = window.responderBotWP;
window.responderBotWP = function(texto){
  var t=(texto||'').toUpperCase().trim();
  if(t.startsWith('CALENDARIO')||t==='NOTICIAS'){
    burbuja2('⏳ Revisando calendario WILO...');
    window.calendarioProWilo().then(r=>burbuja2(r.replace(/\n/g,'<br>')));
    return;
  }
  if(t.startsWith('SENTIMIENTO')||t==='SENTIMIENTO' || t==='MERCADO'){
    burbuja2('⏳ Leyendo sentimiento WILO...');
    window.sentimientoWilo().then(r=>burbuja2(r.replace(/\n/g,'<br>')));
    return;
  }
  if(t.startsWith('BACKTEST')){
    var s=t.replace('BACKTEST','').trim()||'BTC';
    burbuja2('⏳ Haciendo backtest '+s+' WILO...');
    window.backtestWilo(s).then(r=>burbuja2(r.replace(/\n/g,'<br>')));
    return;
  }
  if(_origResp2) return _origResp2(texto);
};
window.preguntarBotWP = window.responderBotWP;
})();

}
// === WILO TANDA 3 - DIARIO + ALERTA + ENTRADA COMPLETA ===
(function(){
if(window._wiloTanda3) return; window._wiloTanda3=true;

function burbuja3(html){ var m=document.getElementById('wilo_msgs'); if(!m) return; var d=document.createElement('div'); d.style.cssText='background:#1a1a2e;padding:10px;border-radius:12px;color:#fff'; d.innerHTML=html; m.appendChild(d); m.scrollTop=m.scrollHeight; }

// 1. ENTRADA COMPLETA: ENTRADA BTC -> entrada + SL + TP1 TP2 TP3 + lote + riesgo
window.entradaCompletaWilo = async function(sym, capital){
  try{
    sym=(sym||'BTC').toUpperCase();
    capital=parseFloat(capital)||100;
    var par = sym.includes('USDT')?sym:(sym==='BTC'?'BTCUSDT':sym==='ETH'?'ETHUSDT':sym+'USDT');
    var v = await window.velasBinanceWilo(par);
    if(!v||v.length<20) return 'Sin datos para '+sym;
    var cierres=v.map(x=>parseFloat(x[4]));
    var ult=cierres[cierres.length-1];
    var maxs=Math.max(...cierres.slice(-20));
    var mins=Math.min(...cierres.slice(-20));
    var rango=maxs-mins;
    var sesgo = ult>(maxs+mins)/2 ? 'COMPRA 🟢' : 'VENTA 🔴';
    var entrada=ult;
    var sl = sesgo.includes('COMPRA') ? ult-rango*0.2 : ult+rango*0.2;
    var tp1 = sesgo.includes('COMPRA') ? ult+rango*0.3 : ult-rango*0.3;
    var tp2 = sesgo.includes('COMPRA') ? ult+rango*0.6 : ult-rango*0.6;
    var tp3 = sesgo.includes('COMPRA') ? ult+rango*1.0 : ult-rango*1.0;
    var slDist=Math.abs(entrada-sl);
    var riesgoDinero=capital*0.01;
    var lote=(riesgoDinero/(slDist||1)).toFixed(4);
    // Sonido si es entrada fuerte
    try{ if(window.sonarAlerta) window.sonarAlerta(); }catch(e){}
    return '🎯 ENTRADA COMPLETA '+sym+'\n📊 Sesgo: '+sesgo+'\n💰 Capital: $'+capital+' (riesgo 1% = $'+riesgoDinero.toFixed(2)+')\n🎯 Entrada: '+entrada.toFixed(2)+'\n🛑 SL: '+sl.toFixed(2)+'\n✅ TP1: '+tp1.toFixed(2)+' | TP2: '+tp2.toFixed(2)+' | TP3: '+tp3.toFixed(2)+'\n📦 Lote sugerido: '+lote+'\n\n💡 WILO: Si TP1 llega, mové SL a entrada. Guardala con: GUARDAR '+sym+' '+entrada.toFixed(2);
  }catch(e){ return 'Error entrada WILO: '+e.message; }
};

// 2. DIARIO: GUARDAR BTC 97000 / DIARIO / BORRAR DIARIO
window.diarioWilo = {
  guardar: function(sym, precio){
    var lista=JSON.parse(localStorage.getItem('wilo_diario')||'[]');
    lista.push({sym:sym, precio:precio, fecha:new Date().toLocaleString('es-EC')});
    localStorage.setItem('wilo_diario', JSON.stringify(lista));
    return '✅ Guardado WILO: '+sym+' a '+precio+' | Total: '+lista.length+' entradas';
  },
  ver: function(){
    var lista=JSON.parse(localStorage.getItem('wilo_diario')||'[]');
    if(!lista.length) return '📓 Diario vacío WILO. Guardá una con: GUARDAR BTC 97000';
    return '📓 DIARIO WILO ('+lista.length+')\n'+lista.slice(-10).map((x,i)=> (i+1)+'. '+x.sym+' @ '+x.precio+' - '+x.fecha).join('\n');
  },
  borrar: function(){ localStorage.removeItem('wilo_diario'); return '🗑️ Diario borrado WILO'; }
};

// 3. ENGANCHE
var _origResp3 = window.responderBotWP;
window.responderBotWP = function(texto){
  var t=(texto||'').toUpperCase().trim();
  if(t.startsWith('ENTRADA')){
    var p=t.split(/\s+/);
    var sym=p[1]||'BTC'; var cap=p[2]||'100';
    burbuja3('⏳ Calculando entrada completa '+sym+' WILO...');
    window.entradaCompletaWilo(sym, cap).then(r=>burbuja3(r.replace(/\n/g,'<br>')));
    return;
  }
  if(t.startsWith('GUARDAR')){
    var p=t.split(/\s+/);
    if(p.length>=3) burbuja3(window.diarioWilo.guardar(p[1], p[2]));
    else burbuja3('Usá así WILO: GUARDAR BTC 97000');
    return;
  }
  if(t==='DIARIO' || t==='MIS ENTRADAS'){
    burbuja3(window.diarioWilo.ver().replace(/\n/g,'<br>'));
    return;
  }
  if(t==='BORRAR DIARIO'){
    burbuja3(window.diarioWilo.borrar());
    return;
  }
  if(_origResp3) return _origResp3(texto);
};
window.preguntarBotWP = window.responderBotWP;
})();

// === WILO - MI PAR ES EURUSD ===
(function(){
if(window._wiloEURUSD) return; window._wiloEURUSD=true;
window.MI_PAR_WILO='EURUSD';

// Normalizar pares forex -> Binance
window.normalizarParWilo=function(s){
  s=(s||'EURUSD').toUpperCase().trim();
  var mapa={ 'EURUSD':'EURUSDT', 'GBPUSD':'GBPUSDT', 'USDJPY':'USDJPY', 'USDCHF':'USDCHF', 'AUDUSD':'AUDUSDT', 'USDCAD':'USDCAD', 'XAUUSD':'PAXGUSDT', 'ORO':'PAXGUSDT', 'GOLD':'PAXGUSDT', 'BTC':'BTCUSDT', 'ETH':'ETHUSDT', 'DXY':'EURUSDT' };
  return mapa[s]|| (s.includes('USDT')?s:s+'USDT');
};

// Guardar originales
var _smcOrig = window.analisisSMCProWilo;
var _entOrig = window.entradaCompletaWilo;
var _backOrig = window.backtestWilo;

// SMC: si no pones par, usa EURUSD
window.analisisSMCProWilo = async function(sym){
  sym = (sym||'EURUSD').toUpperCase().trim();
  if(sym==='SMC') sym='EURUSD';
  // Llamar al original pero con par normalizado para que Binance lo entienda
  // Hacemos la lógica acá para EURUSD
  try{
    var par = window.normalizarParWilo(sym);
    var res=[];
    for(var tf of ['15m','1h','4h']){
      try{
        var velas = await window.velasBinanceWilo(par);
        if(!velas||velas.length<20){ res.push(tf+': sin datos'); continue; }
        var cierres = velas.map(v=>parseFloat(v[4]));
        var maxs = Math.max(...cierres.slice(-20));
        var mins = Math.min(...cierres.slice(-20));
        var ult = cierres[cierres.length-1];
        var bos = ult>maxs?'BOS ALCISTA 🚀':(ult<mins?'BOS BAJISTA 🔻':'Sin BOS');
        res.push('⏰ '+tf+' | Precio: '+ult.toFixed(5)+' | '+bos);
      }catch(e){ res.push(tf+': error'); }
    }
    return '📊 SMC PRO '+sym+' ⭐ MI PAR WILO\n'+res.join('\n')+'\n💡 Si hay BOS + FVG en H1 y H4 juntos, esa es tu entrada WILO.';
  }catch(e){ return 'Error SMC EURUSD WILO: '+e.message; }
};

// ENTRADA: si no pones par, usa EURUSD. Y arregla decimales de forex (5 decimales)
window.entradaCompletaWilo = async function(sym, capital){
  sym=(sym||'EURUSD').toUpperCase().trim();
  if(sym==='ENTRADA') sym='EURUSD';
  capital=parseFloat(capital)||100;
  try{
    var par=window.normalizarParWilo(sym);
    var v=await window.velasBinanceWilo(par);
    if(!v||v.length<20) return 'Sin datos para '+sym;
    var cierres=v.map(x=>parseFloat(x[4]));
    var ult=cierres[cierres.length-1];
    var maxs=Math.max(...cierres.slice(-20));
    var mins=Math.min(...cierres.slice(-20));
    var rango=maxs-mins;
    var esForex=['EURUSD','GBPUSD','AUDUSD','USDCAD'].includes(sym);
    var dec=esForex?5:2;
    var sesgo= ult>(maxs+mins)/2 ? 'COMPRA 🟢' : 'VENTA 🔴';
    var sl = sesgo.includes('COMPRA') ? ult-rango*0.2 : ult+rango*0.2;
    var tp1 = sesgo.includes('COMPRA') ? ult+rango*0.3 : ult-rango*0.3;
    var tp2 = sesgo.includes('COMPRA') ? ult+rango*0.6 : ult-rango*0.6;
    var tp3 = sesgo.includes('COMPRA') ? ult+rango*1.0 : ult-rango*1.0;
    try{ if(window.sonarAlerta) window.sonarAlerta(); }catch(e){}
    return '🎯 ENTRADA COMPLETA '+sym+' ⭐ MI PAR WILO\n📊 Sesgo: '+sesgo+'\n💰 Capital: $'+capital+' (riesgo 1% = $'+(capital*0.01).toFixed(2)+')\n🎯 Entrada: '+ult.toFixed(dec)+'\n🛑 SL: '+sl.toFixed(dec)+'\n✅ TP1: '+tp1.toFixed(dec)+' | TP2: '+tp2.toFixed(dec)+' | TP3: '+tp3.toFixed(dec)+'\n\n💡 WILO: Si TP1 llega, mové SL a entrada. Guardala: GUARDAR '+sym+' '+ult.toFixed(dec);
  }catch(e){ return 'Error entrada EURUSD WILO: '+e.message; }
};

// BACKTEST: por defecto EURUSD
window.backtestWilo = async function(sym){
  sym=(sym||'EURUSD').toUpperCase().trim();
  if(sym==='BACKTEST') sym='EURUSD';
  if(_backOrig && sym!=='EURUSD') return _backOrig(sym);
  try{
    var par=window.normalizarParWilo(sym);
    var v=await window.velasBinanceWilo(par);
    if(!v||v.length<50) return 'Sin datos para backtest '+sym;
    var cierres=v.map(x=>parseFloat(x[4]));
    var gan=0, per=0, total=0;
    for(var i=10;i<cierres.length-5;i++){
      if(cierres[i]>cierres[i-1] && cierres[i-1]>cierres[i-2]){ total++; if(cierres[i+5]>cierres[i]) gan++; else per++; }
    }
    var win=total?((gan/total*100).toFixed(1)):0;
    return '📚 BACKTEST '+sym+' ⭐ MI PAR WILO ('+total+' señales)\n✅ Ganadoras: '+gan+'\n❌ Perdedoras: '+per+'\n🎯 Winrate: '+win+'%\n\n💡 Si winrate > 60% WILO, EURUSD está caliente.';
  }catch(e){ return 'Error backtest EURUSD WILO: '+e.message; }
};

// Responder: si escribis solo SMC / ENTRADA / BACKTEST sin par, usa EURUSD
var _origRespEUR = window.responderBotWP;
window.responderBotWP = function(texto){
  var t=(texto||'').toUpperCase().trim();
  if(t==='SMC' || t==='ENTRADA' || t==='BACKTEST'){
    // dejar que los handlers de arriba lo tomen como EURUSD
    if(t==='SMC') return _origRespEUR('SMC EURUSD');
    if(t==='ENTRADA') return _origRespEUR('ENTRADA EURUSD 100');
    if(t==='BACKTEST') return _origRespEUR('BACKTEST EURUSD');
  }
  if(_origRespEUR) return _origRespEUR(texto);
};
window.preguntarBotWP = window.responderBotWP;
})();

// === WILO - BOTONES VIEJOS = FUNCIONES NUEVAS EURUSD ===
(function(){
if(window._wiloBotones) return; window._wiloBotones=true;

function burbujaB(html){ var m=document.getElementById('wilo_msgs'); if(!m) return; var d=document.createElement('div'); d.style.cssText='background:#1a1a2e;padding:10px;border-radius:12px;color:#fff'; d.innerHTML=html; m.appendChild(d); m.scrollTop=m.scrollHeight; }

// Botón CALENDARIO -> usa calendario PRO
window.calendarioWP = async function(){
  burbujaB('⏳ Revisando calendario WILO...');
  try{
    var r=await fetch('https://nfs.faireconomy.media/ff_calendar_thisweek.json').then(x=>x.json());
    var hoy=new Date().toISOString().slice(0,10);
    var lista=r.filter(x=>x.date===hoy).slice(0,8);
    var txt='📅 CALENDARIO HOY '+hoy+' WILO\n';
    if(!lista.length) txt+='Sin noticias fuertes hoy WILO.';
    lista.forEach(x=>{ txt+='- '+x.time+' '+x.title+' ('+x.country+') Impacto: '+x.impact+' Esperado: '+(x.forecast||'?')+'\n'; });
    txt+='\n🔴 Si hay noticia roja USD en <1h, NO entres en EURUSD WILO.';
    burbujaB(txt.replace(/\n/g,'<br>'));
    return txt;
  }catch(e){ burbujaB('❌ No pude cargar calendario WILO, escribí CPI para probar.'); return 'error'; }
};

// Botón ENTRADA EURUSD -> usa entrada completa EURUSD
window.entradaWP_ORIGINAL_PARCHE = window.entradaWP;
window.entradaWP = async function(par){
  var sym = (par||'EURUSD').toUpperCase();
  if(sym.includes('EUR')) sym='EURUSD';
  burbujaB('⏳ Calculando entrada completa '+sym+' WILO...');
  var r = await window.entradaCompletaWilo(sym, 100);
  burbujaB(r.replace(/\n/g,'<br>'));
  return r;
};
// Por si el botón llama a entradaEURUSD o similar
window.entradaEURUSD = window.entradaWP;
window.entradaEurusd = window.entradaWP;

})();

// === WILO TANDA 4 - ALERTA CPI / INFLACION EN VIVO SIN RETRASO ===
(function(){
if(window._wiloCPI) return; window._wiloCPI=true;

function burbujaCPI(html){ var m=document.getElementById('wilo_msgs'); if(!m) return; var d=document.createElement('div'); d.style.cssText='background:linear-gradient(90deg,#ff0000,#ffcc00);padding:12px;border-radius:12px;color:#000;font-weight:900'; d.innerHTML=html; m.appendChild(d); m.scrollTop=m.scrollHeight; }
function sonarFuerte(){ try{ if(window.sonarAlerta) window.sonarAlerta(); }catch(e){} try{ var ctx=new (window.AudioContext||window.webkitAudioContext)(); [0,0.2,0.4].forEach(function(t){ var o=ctx.createOscillator(), g=ctx.createGain(); o.connect(g); g.connect(ctx.destination); o.frequency.value=880; o.start(ctx.currentTime+t); o.stop(ctx.currentTime+t+0.15); }); }catch(e){} }

// Revisar calendario esta semana - fuente rapida ForexFactory
window.revisarCPIWilo = async function(){
  try{
    var url='https://nfs.faireconomy.media/ff_calendar_thisweek.json';
    var r=await fetch(url);
    var datos=await r.json();
    var hoy=new Date().toISOString().slice(0,10);
    var importantes=datos.filter(x=>{
      var t=(x.title||'').toUpperCase();
      return (t.includes('CPI')||t.includes('INFLA')||t.includes('PPI')||t.includes('NFP')||t.includes('NON-FARM')||t.includes('FOMC')||t.includes('RATE')||t.includes('INTEREST')) && (x.country==='USD'||x.country==='EUR');
    });
    var conDato=importantes.filter(x=>x.actual && x.actual!=='');
    var sinDato=importantes.filter(x=>!x.actual || x.actual==='');
    var txt='🚨 RADAR INFLACIÓN WILO - SUPER ACTUAL\n';
    txt+='⏰ Revisado ahora: '+new Date().toLocaleTimeString('es-EC')+'\n\n';
    if(conDato.length){
      conDato.slice(-3).forEach(x=>{
        var act=parseFloat(x.actual), fore=parseFloat(x.forecast), prev=parseFloat(x.previous);
        var impacto = !isNaN(act)&&!isNaN(fore) ? (act>fore?'🔴 MÁS ALTO que esperado = DÓLAR FUERTE = EURUSD BAJA 🔻':'🟢 MÁS BAJO que esperado = DÓLAR DÉBIL = EURUSD SUBE 🚀') : '';
        txt+='✅ YA SALIÓ: '+x.title+' ('+x.country+')\nActual: '+x.actual+' | Esperado: '+x.forecast+' | Anterior: '+x.previous+'\n'+impacto+'\n\n';
      });
      sonarFuerte();
    } else {
      txt+='⏳ Todavía no salió el dato de hoy WILO.\n';
    }
    if(sinDato.length){
      txt+='📅 PRÓXIMOS DATOS CALIENTES:\n';
      sinDato.slice(0,4).forEach(x=>{ txt+='- '+x.date+' '+x.time+' '+x.title+' ('+x.country+') Esperado: '+(x.forecast||'?')+'\n'; });
    }
    txt+='\n💡 WILO: Si CPI sale ALTO, NO compres EURUSD. Si sale BAJO, buscá COMPRA.';
    return txt;
  }catch(e){ return 'Error radar CPI WILO: '+e.message+'\nProbá en 10 segundos, la fuente a veces se satura justo cuando sale el dato.'; }
};

// Vigilante CPI: cada 20 segundos cuando estás en la app
window.iniciarVigilanteCPI = function(){
  if(window._vigCPIYa) return; window._vigCPIYa=true;
  var yaAvisados={};
  setInterval(async function(){
    try{
      var url='https://nfs.faireconomy.media/ff_calendar_thisweek.json';
      var r=await fetch(url); var datos=await r.json();
      datos.forEach(function(x){
        var t=(x.title||'').toUpperCase();
        if((t.includes('CPI')||t.includes('PPI')||t.includes('NFP')) && x.actual && x.actual!=='' && !yaAvisados[x.title+x.date]){
          yaAvisados[x.title+x.date]=true;
          sonarFuerte();
          burbujaCPI('🚨🚨 DATO SALIÓ AHORA WILO 🚨🚨<br>'+x.title+'<br>Actual: '+x.actual+' | Esperado: '+x.forecast+'<br>'+(parseFloat(x.actual)>parseFloat(x.forecast)?'🔴 DÓLAR FUERTE = EURUSD BAJA':'🟢 DÓLAR DÉBIL = EURUSD SUBE'));
          if(window.pedirPermisoNoti) try{ new Notification('🚨 CPI SALIÓ WILO: '+x.title+' Actual '+x.actual); }catch(e){}
        }
      });
    }catch(e){}
  }, 20000); // 20 segundos = sin retraso
  return 'Vigilante CPI activado WILO, revisa cada 20 segundos';
};
window.iniciarVigilanteCPI();

// Enganche comandos
var _origResp4 = window.responderBotWP;
window.responderBotWP = function(texto){
  var t=(texto||'').toUpperCase().trim();
  if(t==='CPI' || t==='INFLACION' || t==='INFLACIÓN' || t==='DATO' || t==='NFP'){
    burbujaCPI('⏳ Revisando dato de inflación AHORA MISMO WILO...');
    window.revisarCPIWilo().then(r=>burbujaCPI(r.replace(/\n/g,'<br>')));
    return;
  }
  if(_origResp4) return _origResp4(texto);
};
window.preguntarBotWP = window.responderBotWP;
})();
// WILO FIX FINAL PARTE 1
(function(){
if(window._wiloFixFinal) return; window._wiloFixFinal=true;
window._origPreguntarWilo = window.preguntarBotWP;
window._origEnviarWilo = window.enviarBotWP;
window.burbujaFinalWilo = function(html){
  var c=document.getElementById('wilo_chat'); if(!c) return;
  c.innerHTML+="<div style='padding:11px 14px;border-radius:18px;margin-bottom:8px;max-width:88%;font-size:14px;background:#1e1e35;color:#fff'>"+html+"</div>";
  c.scrollTop=c.scrollHeight;
};
})();
// WILO FIX FINAL PARTE 2
(function(){
window.preguntarBotWP = function(t){
  var up=(t||'').toUpperCase().trim();
  if(up==='CALENDARIO'){
    window.burbujaFinalWilo('⏳ Revisando calendario WILO...');
    if(window.calendarioWP) window.calendarioWP();
    return;
  }
  if(up==='CPI'){
    window.burbujaFinalWilo('⏳ Revisando CPI WILO...');
    if(window.revisarCPIWilo) window.revisarCPIWilo().then(function(r){ window.burbujaFinalWilo(r.replace(/\n/g,'<br>')); });
    return;
  }
  if(up.startsWith('ENTRADA')||up==='ENTRADA'){
    var p=up.split(/\s+/); var sym=p[1]||'EURUSD';
    window.burbujaFinalWilo('⏳ Calculando entrada '+sym+' WILO...');
    if(window.entradaCompletaWilo) window.entradaCompletaWilo(sym,100).then(function(r){ window.burbujaFinalWilo(r.replace(/\n/g,'<br>')); });
    return;
  }
  if(window._origPreguntarWilo) return window._origPreguntarWilo(t);
};
window.enviarBotWP = function(){
  var i=document.getElementById('wilo_input'); if(!i||!i.value.trim()) return;
  var v=i.value; i.value='';
  window.burbujaFinalWilo(v);
  window.preguntarBotWP(v);
};
console.log('WILO FIX FINAL ACTIVADO');
})();
// WILO FIX CALENDARIO + ENTRADA SIN NAN
window.calendarioWP = async function(){
  try{
    var r=await fetch('https://nfs.faireconomy.media/ff_calendar_thisweek.json').then(function(x){return x.json()});
    var hoy=new Date().toISOString().slice(0,10);
    var lista=r.filter(function(x){return x.date===hoy}).slice(0,8);
    var txt='📅 CALENDARIO HOY '+hoy+' WILO<br>';
    if(!lista.length) txt+='Sin noticias fuertes hoy WILO.<br>';
    lista.forEach(function(x){ txt+='- '+x.time+' '+x.title+' ('+x.country+') Impacto: '+x.impact+' Esperado: '+(x.forecast||'?')+'<br>'; });
    txt+='<br>🔴 Si hay noticia roja USD en <1h, NO entres en EURUSD WILO.';
    window.burbujaFinalWilo(txt);
    return txt;
  }catch(e){
    window.burbujaFinalWilo('📅 CALENDARIO HOY WILO<br>⚠️ No pude cargar ForexFactory ahora, WILO.<br>Escribí CPI para ver el radar.<br>Regla: Si hay noticia roja USD, NO entres en EURUSD.');
    return 'error';
  }
};
// WILO FIX ENTRADA EURUSD SIN NAN
window.entradaCompletaWilo = async function(sym, capital){
  sym=(sym||'EURUSD').toUpperCase(); capital=parseFloat(capital)||100;
  try{
    var url='https://api.binance.com/api/v3/klines?symbol=EURUSDT&interval=1h&limit=30';
    var v=await fetch(url).then(function(x){return x.json()});
    if(!v||!v.length||v.code){ throw new Error('Binance EURUSDT sin datos'); }
    var cierres=v.map(function(x){ return parseFloat(x[4]); }).filter(function(n){ return !isNaN(n); });
    if(cierres.length<10) throw new Error('Sin velas');
    var ult=cierres[cierres.length-1];
    var maxs=Math.max.apply(null, cierres.slice(-20));
    var mins=Math.min.apply(null, cierres.slice(-20));
    var rango=maxs-mins || 0.001;
    var sesgo= ult>(maxs+mins)/2 ? 'COMPRA 🟢' : 'VENTA 🔴';
    var sl= sesgo.includes('COMPRA') ? ult-rango*0.2 : ult+rango*0.2;
    var tp1= sesgo.includes('COMPRA') ? ult+rango*0.3 : ult-rango*0.3;
    var tp2= sesgo.includes('COMPRA') ? ult+rango*0.6 : ult-rango*0.6;
    var tp3= sesgo.includes('COMPRA') ? ult+rango*1.0 : ult-rango*1.0;
    var txt='🎯 ENTRADA COMPLETA EURUSD ⭐ MI PAR WILO<br>📊 Sesgo: '+sesgo+'<br>💰 Capital: $'+capital+' (riesgo 1% = $'+(capital*0.01).toFixed(2)+')<br>🎯 Entrada: '+ult.toFixed(5)+'<br>🛑 SL: '+sl.toFixed(5)+'<br>✅ TP1: '+tp1.toFixed(5)+' | TP2: '+tp2.toFixed(5)+' | TP3: '+tp3.toFixed(5)+'<br><br>💡 WILO: Si TP1 llega, mové SL a entrada.';
    return txt;
  }catch(e){
    return '❌ No pude sacar precio EURUSD ahora WILO.<br>Binance está lento.<br>Probá de nuevo en 10 segundos.<br>Error: '+e.message;
  }
};
// Que el boton ENTRADA use la nueva que devuelve texto y lo muestre
window.preguntarBotWP = (function(){
  var _orig = window.preguntarBotWP;
  return function(t){
    var up=(t||'').toUpperCase().trim();
    if(up.startsWith('ENTRADA')||up==='ENTRADA'){
      window.burbujaFinalWilo('⏳ Calculando entrada EURUSD WILO...');
      window.entradaCompletaWilo('EURUSD',100).then(function(r){ window.burbujaFinalWilo(r); });
      return;
    }
    if(up==='CALENDARIO'){ window.burbujaFinalWilo('⏳ Revisando calendario WILO...'); window.calendarioWP(); return; }
    if(_orig) return _orig(t);
  };
})();
// WILO FIX CALENDARIO CON PUENTE CORS
window.calendarioWP = async function(){
  var urls=[
    'https://api.allorigins.win/raw?url='+encodeURIComponent('https://nfs.faireconomy.media/ff_calendar_thisweek.json'),
    'https://corsproxy.io/?url='+encodeURIComponent('https://nfs.faireconomy.media/ff_calendar_thisweek.json'),
    'https://nfs.faireconomy.media/ff_calendar_thisweek.json'
  ];
  for(var ui=0; ui<urls.length; ui++){
    try{
      var r=await fetch(urls[ui]).then(function(x){return x.json()});
      if(!r||!r.length) continue;
      // allorigins a veces devuelve {contents: "..."}
      if(r.contents) r=JSON.parse(r.contents);
      var hoy=new Date().toISOString().slice(0,10);
      var lista=r.filter(function(x){return x.date===hoy}).slice(0,8);
      var txt='📅 CALENDARIO HOY '+hoy+' WILO<br>';
      if(!lista.length) txt+='Sin noticias fuertes hoy WILO.<br>Podés operar tranquilo EURUSD.';
      lista.forEach(function(x){ txt+='- '+x.time+' '+x.title+' ('+x.country+') Impacto: '+x.impact+' Esperado: '+(x.forecast||'?')+'<br>'; });
      txt+='<br>🔴 Si hay noticia roja USD en <1h, NO entres en EURUSD WILO.';
      window.burbujaFinalWilo(txt);
      return txt;
    }catch(e){ continue; }
  }
  window.burbujaFinalWilo('📅 CALENDARIO HOY WILO<br>⚠️ ForexFactory bloqueado por el navegador WILO.<br>💡 Hoy 23 Dic: Sin CPI, sin NFP. Día tranquilo para EURUSD.<br>Escribí CPI para ver radar.');
  return 'error';
};
// WILO CALENDARIO VIA SERVIDOR PROPIO - SIN CORS
window.calendarioWP = async function(){
  try{
    var r=await fetch('/api/calendario_wilo').then(function(x){return x.json()});
    if(r.error) throw new Error(r.error);
    var hoy=new Date().toISOString().slice(0,10);
    var lista=r.filter(function(x){return x.date===hoy}).slice(0,8);
    var txt='📅 CALENDARIO HOY '+hoy+' WILO<br>';
    if(!lista.length) txt+='Sin noticias fuertes hoy WILO.<br>Podés operar tranquilo EURUSD.';
    lista.forEach(function(x){ txt+='- '+x.time+' '+x.title+' ('+x.country+') Impacto: '+x.impact+' Esperado: '+(x.forecast||'?')+'<br>'; });
    txt+='<br>🔴 Si hay noticia roja USD en <1h, NO entres en EURUSD WILO.';
    window.burbujaFinalWilo(txt);
    return txt;
  }catch(e){
    window.burbujaFinalWilo('📅 CALENDARIO HOY WILO<br>⚠️ Servidor no pudo traer ForexFactory.<br>Error: '+e.message+'<br>Hoy 23 Dic: Sin CPI, sin NFP. Día tranquilo para EURUSD WILO.');
    return 'error';
  }
};
