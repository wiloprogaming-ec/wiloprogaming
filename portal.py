import urllib.request, urllib.parse, re, json

def _css():
    return '''<style>
*{box-sizing:border-box}
body{margin:0;font-family:Arial,sans-serif;background:radial-gradient(800px 400px at 50% -10%,#2a0066 0%,#0f0f1a 55%,#000 100%);color:#fff;min-height:100vh;padding:0 12px 30px}
.logo{text-align:center;font-size:44px;font-weight:900;margin-top:26px;letter-spacing:1px;background:linear-gradient(90deg,#00ff88,#00ccff,#ff00aa,#ffcc00);-webkit-background-clip:text;-webkit-text-fill-color:transparent;filter:drop-shadow(0 0 18px rgba(0,255,136,.4))}
.sub{text-align:center;color:#bbb;font-size:13px;margin:6px 0 18px}
.caja{max-width:500px;margin:0 auto;background:rgba(255,255,255,.09);backdrop-filter:blur(16px);border:1px solid rgba(255,255,255,.18);border-radius:28px;padding:22px;box-shadow:0 20px 60px rgba(0,0,0,.6)}
.caja input{width:100%;padding:17px 18px;border-radius:18px;border:1px solid rgba(255,255,255,.25);background:rgba(0,0,0,.55);color:#fff;font-size:16px;outline:none}
.caja input::placeholder{color:#888}
.caja button{width:100%;margin-top:12px;padding:16px;border:none;border-radius:18px;background:linear-gradient(90deg,#00ff88,#00ccff);color:#000;font-weight:900;font-size:17px;cursor:pointer}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:16px}
.grid a{display:flex;align-items:center;justify-content:center;gap:8px;text-align:center;padding:16px 8px;border-radius:18px;text-decoration:none;font-weight:900;font-size:15px;color:#fff;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.15)}
.aviso{max-width:500px;margin:18px auto 0;text-align:center;font-size:12px;line-height:1.7;color:#aaa;background:rgba(0,255,136,.08);border:1px solid rgba(0,255,136,.25);border-radius:18px;padding:14px}
.aviso b{color:#00ff88}
.chips{max-width:500px;margin:12px auto 0;display:flex;flex-wrap:wrap;gap:8px;justify-content:center}
.chips a{color:#ffcc00;background:rgba(255,204,0,.1);border:1px solid rgba(255,204,0,.25);padding:8px 12px;border-radius:20px;text-decoration:none;font-size:12px;font-weight:700}
.card{max-width:500px;margin:10px auto;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.15);border-radius:18px;padding:14px;text-align:left}
.card b{color:#fff}.card p{color:#bbb;font-size:13px;line-height:1.5}

/* WILO MEJORA - solo agrega, no borra */
.caja input:focus{border-color:#00ff88!important;box-shadow:0 0 0 3px rgba(0,255,136,.25)!important}
.caja button{box-shadow:0 8px 25px rgba(0,255,136,.35)!important;transition:transform .15s}
.caja button:active{transform:scale(.97)}
.grid a{transition:transform .15s}
.grid a:active{transform:scale(.95)}
.chips a:active{transform:scale(.93)}
.card{transition:transform .15s}
.card:active{transform:scale(.98)}
.logo{animation:wiloBrillo 3s ease-in-out infinite}
@keyframes wiloBrillo{0%,100%{filter:drop-shadow(0 0 18px rgba(0,255,136,.4))}50%{filter:drop-shadow(0 0 28px rgba(255,0,170,.5))}}

/* WILO 18+ */
.boton18{max-width:500px;margin:16px auto 0;background:linear-gradient(90deg,#ff0066,#7b00ff);border-radius:20px;padding:14px;text-align:center;font-weight:900;cursor:pointer;box-shadow:0 8px 25px rgba(255,0,102,.35)}
.boton18 small{display:block;font-weight:400;font-size:11px;opacity:.8;margin-top:4px}
.xxx-caja{max-width:500px;margin:14px auto;background:rgba(255,0,102,.08);border:1px solid rgba(255,0,102,.3);border-radius:20px;padding:16px;display:none}
.xxx-caja input{width:100%;padding:14px;border-radius:14px;border:1px solid #333;background:#111;color:#fff}
.xxx-caja button{width:100%;margin-top:10px;padding:14px;border:none;border-radius:14px;background:#ff0066;color:#fff;font-weight:900}
.xxx-grid{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:12px}
.xxx-grid a{background:rgba(255,255,255,.08);border-radius:12px;padding:10px;text-decoration:none;color:#fff;font-size:12px;font-weight:700}
</style>'''

def pagina_portal():
    return "<html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>WILO PRIVADO</title>"+_css()+"</head><body><div class='logo'>🕶️ WILO PRIVADO</div><div class='sub'>By WiloProGaming - Busca sin que te rastreen - Sin captcha</div><div class='caja'><form action='/anon-go' method='get'><input name='q' placeholder='🔍 Busca o pega un link... Ej: wiloprogaming' required><button type='submit'>🚀 BUSCAR PRIVADO</button></form><div class='grid'><a href='/wilotube' style='background:#ff0000'>▶️ WILO TUBE</a><a href='/musica?yo=wp' style='background:linear-gradient(90deg,#ffcc00,#ff00aa)'>🎵 MÚSICA LIBRE</a><a href='/wilotube' style='background:#111'>▶️ YouTube</a><a href='/anon-go?q=https%3A%2F%2Fes.wikipedia.org' style='background:#fff;color:#000'>📖 Wikipedia</a></div></div><div class='chips'><a href='/anon-go?q=wiloprogaming'>👑 wiloprogaming</a><a href='/anon-go?q=bad+bunny'>🎤 Bad Bunny</a><a href='/anon-go?q=minecraft'>🎮 Minecraft</a><a href='/anon-go?q=lofi'>🎧 Lofi</a></div><div class='aviso'>✅ <b>Sin Cookies</b> &nbsp; ✅ <b>Sin Anuncios</b> &nbsp; ✅ <b>Sin Rastreadores</b><br>✅ <b>Sin Captcha</b> - Busca tranquilo, WILO<br>El sitio ve la IP del servidor WILO, no la tuya.<br>No usar para banco o contraseñas.<br><br>© WiloProGaming</div><br><a href='/' style='color:#00ff88;display:block;text-align:center'>⬅ Volver a WILO</a></body></html>"

def es_url(texto):
    t=(texto or "").strip()
    if t.startswith("http://") or t.startswith("https://"):
        return t
    if "." in t and " " not in t and len(t) < 100:
        return "https://" + t
    return None

def abrir_anonimo(texto):
    texto=(texto or "").strip()
    if not texto:
        return pagina_portal()
    url=es_url(texto)
    # Si es busqueda: Wikipedia API + links directos, sin DDG, sin captcha
    if not url:
        q=urllib.parse.quote(texto)
        cards=""
        try:
            api="https://es.wikipedia.org/w/api.php?action=query&list=search&srsearch="+q+"&format=json&srlimit=5"
            req=urllib.request.Request(api, headers={"User-Agent":"WILO/1.0"})
            raw=urllib.request.urlopen(req, timeout=8).read().decode("utf-8", errors="ignore")
            j=json.loads(raw)
            for r in j.get("query",{}).get("search",[]):
                titulo=r.get("title","")
                snip=re.sub(r"<[^>]+>","",r.get("snippet",""))
                link="https://es.wikipedia.org/wiki/"+urllib.parse.quote(titulo.replace(" ","_"))
                cards+=f"<div class='card'><b>📖 {titulo}</b><p>{snip}...</p><a href='/anon-go?q={urllib.parse.quote(link)}' style='color:#00ff88;font-weight:700'>Abrir en Privado →</a></div>"
        except Exception:
            cards=""
        yt="https://www.youtube.com/results?search_query="+q
        wiki="https://es.wikipedia.org/wiki/"+texto.replace(" ","_")
        arc="https://archive.org/search?query="+q
        return "<html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>WILO PRIVADO</title>"+_css()+"</head><body><div class='logo'>🕶️ WILO PRIVADO</div><div class='caja' style='text-align:center'><b>Resultados para: "+texto+"</b><br><br><a href='/wilotube?url="+urllib.parse.quote(yt)+"' style='display:block;background:#ff0000;color:#fff;padding:14px;border-radius:14px;text-decoration:none;font-weight:900;margin:6px'>▶️ Ver en YouTube - "+texto+"</a><a href='/anon-go?q="+urllib.parse.quote(wiki)+"' style='display:block;background:#fff;color:#000;padding:14px;border-radius:14px;text-decoration:none;font-weight:900;margin:6px'>📖 Wikipedia - "+texto+"</a><a href='/anon-go?q="+urllib.parse.quote(arc)+"' style='display:block;background:#ff6600;color:#fff;padding:14px;border-radius:14px;text-decoration:none;font-weight:900;margin:6px'>📚 Archive.org - "+texto+"</a><br><a href='/anon' style='color:#00ff88'>🔍 Nueva búsqueda</a> | <a href='/' style='color:#00ff88'>WILO</a></div>"+cards+"<div class='aviso'>✅ Sin Cookies - Sin Anuncios - Sin Rastreadores - Sin Captcha<br>© WiloProGaming</div></body></html>"
    # Si es URL: cargar y limpiar
    try:
        req=urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0","Accept":"text/html","Accept-Language":"es-ES"})
        data=urllib.request.urlopen(req, timeout=10).read().decode("utf-8", errors="ignore")
    except Exception:
        return "<html><head><meta charset='utf-8'></head><body style='background:#000;color:#fff;text-align:center;padding:30px;font-family:Arial'><h1>SUPER PRIVADO</h1><p>No se pudo cargar, pero puedes ir directo:</p><br><a href='/anon' style='color:#00ff88'>Nueva búsqueda</a></body></html>"
    data=re.sub(r"<script.*?</script>", "", data, flags=re.DOTALL|re.IGNORECASE)
    data=re.sub(r"<noscript.*?</noscript>", "", data, flags=re.DOTALL|re.IGNORECASE)
    data=re.sub(r"<iframe.*?</iframe>", "", data, flags=re.DOTALL|re.IGNORECASE)
    data=re.sub(r"google-analytics|googletagmanager|facebook\.net|connect\.facebook", "", data, flags=re.IGNORECASE)
    aviso="<div style='background:linear-gradient(90deg,#00ff88,#00ccff);color:#000;padding:10px;font-weight:900;font-size:13px;position:fixed;top:0;left:0;right:0;z-index:99;text-align:center'>SUPER PRIVADO - Sin Cookies - Sin Anuncios - Sin Rastreo - By WiloProGaming <a href='/anon' style='color:#000'>Nueva búsqueda</a> <a href='/' style='color:#000'>WILO</a></div><div style='height:40px'></div>"
    if "<html" not in data.lower():
        data="<html><head><meta charset='utf-8'></head><body style='background:#111;color:#fff;padding:15px;font-family:Arial'>"+data+"</body></html>"
    return aviso+data
