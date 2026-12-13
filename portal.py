# PORTAL PRIVADO WILO - By WiloProGaming - v2 Hermoso + Buscador
import urllib.request, urllib.parse, re

def _css():
    return '''<style>
*{box-sizing:border-box}
body{margin:0;font-family:Arial,sans-serif;background:radial-gradient(800px 400px at 50% -10%,#2a0066 0%,#0f0f1a 55%,#000 100%);color:#fff;min-height:100vh;padding:0 12px 30px}
.logo{text-align:center;font-size:44px;font-weight:900;margin-top:26px;letter-spacing:1px;background:linear-gradient(90deg,#00ff88,#00ccff,#ff00aa,#ffcc00);-webkit-background-clip:text;-webkit-text-fill-color:transparent;filter:drop-shadow(0 0 18px rgba(0,255,136,.4))}
.sub{text-align:center;color:#bbb;font-size:13px;margin:6px 0 18px}
.caja{max-width:500px;margin:0 auto;background:rgba(255,255,255,.09);backdrop-filter:blur(16px);border:1px solid rgba(255,255,255,.18);border-radius:28px;padding:22px;box-shadow:0 20px 60px rgba(0,0,0,.6)}
.caja input{width:100%;padding:17px 18px;border-radius:18px;border:1px solid rgba(255,255,255,.25);background:rgba(0,0,0,.55);color:#fff;font-size:16px;outline:none}
.caja input::placeholder{color:#888}
.caja button{width:100%;margin-top:12px;padding:16px;border:none;border-radius:18px;background:linear-gradient(90deg,#00ff88,#00ccff);color:#000;font-weight:900;font-size:17px;cursor:pointer;box-shadow:0 8px 25px rgba(0,255,136,.35)}
.caja button:active{transform:scale(.97)}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:16px}
.grid a{display:flex;align-items:center;justify-content:center;gap:8px;text-align:center;padding:16px 8px;border-radius:18px;text-decoration:none;font-weight:900;font-size:15px;color:#fff;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.15)}
.grid a:active{transform:scale(.95)}
.aviso{max-width:500px;margin:18px auto 0;text-align:center;font-size:12px;line-height:1.7;color:#aaa;background:rgba(0,255,136,.08);border:1px solid rgba(0,255,136,.25);border-radius:18px;padding:14px}
.aviso b{color:#00ff88}
.chips{max-width:500px;margin:12px auto 0;display:flex;flex-wrap:wrap;gap:8px;justify-content:center}
.chips a{color:#ffcc00;background:rgba(255,204,0,.1);border:1px solid rgba(255,204,0,.25);padding:8px 12px;border-radius:20px;text-decoration:none;font-size:12px;font-weight:700}
</style>'''
def pagina_portal():
    return """<html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>WILO PRIVADO</title>"""+_css()+"""</head><body><div class='logo'>🕶️ WILO PRIVADO</div><div class='sub'>By WiloProGaming - Busca sin que te rastreen - Sin captcha</div><div class='caja'><form action='/anon-go' method='get'><input name='q' placeholder='🔍 Busca o pega un link... Ej: wiloprogaming' required><button type='submit'>🚀 BUSCAR PRIVADO</button></form><div class='grid'><a href='/wilotube' style='background:#ff0000'>▶️ WILO TUBE</a><a href='/musica?yo=wp' style='background:linear-gradient(90deg,#ffcc00,#ff00aa)'>🎵 MÚSICA LIBRE</a><a href='/anon-go?q=https%3A%2F%2Fwww.youtube.com' style='background:#111'>▶️ YouTube</a><a href='/anon-go?q=https%3A%2F%2Fes.wikipedia.org' style='background:#fff;color:#000'>📖 Wikipedia</a></div></div><div class='chips'><a href='/anon-go?q=wiloprogaming'>👑 wiloprogaming</a><a href='/anon-go?q=bad+bunny'>🎤 Bad Bunny</a><a href='/anon-go?q=minecraft'>🎮 Minecraft</a><a href='/anon-go?q=lofi'>🎧 Lofi</a></div><div class='aviso'>✅ <b>Sin Cookies</b> &nbsp; ✅ <b>Sin Anuncios</b> &nbsp; ✅ <b>Sin Rastreadores</b><br>✅ <b>Sin Captcha</b> - Busca tranquilo, WILO<br>El sitio ve la IP del servidor WILO, no la tuya.<br>No usar para banco o contraseñas.<br><br>© WiloProGaming</div><br><a href='/' style='color:#00ff88;display:block;text-align:center'>⬅ Volver a WILO</a></body></html>"""
# pagina_portal()
    url=es_url(texto)
    es_busqueda=False
    if not url:
        es_busqueda=True
        q=urllib.parse.quote(texto)
        url="https://lite.duckduckgo.com/lite/?q="+q
    try:
        req=urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0","Accept":"text/html","Accept-Language":"es-ES"})
        data=urllib.request.urlopen(req, timeout=12).read().decode("utf-8", errors="ignore")
    except Exception:
        q_url=urllib.parse.quote("https://www.youtube.com/results?search_query="+texto)
        g_url=urllib.parse.quote("https://duckduckgo.com/?q="+texto)
        d_url=urllib.parse.quote("https://lite.duckduckgo.com/lite/?q="+texto)
        a_url=urllib.parse.quote("https://archive.org/search?query="+texto)
        w_url=urllib.parse.quote("https://es.wikipedia.org/wiki/"+texto.replace(" ","_"))
        return "<html><head><meta charset='utf-8'></head><body style='background:#000;color:#fff;text-align:center;padding:30px;font-family:Arial'><h1>SUPER PRIVADO</h1><p>No se pudo cargar, pero puedes ir directo:</p><br><a href='/anon-go?q="+q_url+"' style='display:block;background:#ff0000;color:#fff;padding:14px;border-radius:15px;text-decoration:none;margin:8px'>YouTube - "+texto+"</a><a href='/anon-go?q="+w_url+"' style='display:block;background:#fff;color:#000;padding:14px;border-radius:15px;text-decoration:none;margin:8px'>Wikipedia - "+texto+"</a><br><a href='/anon' style='color:#00ff88'>Nueva busqueda</a><script>if('serviceWorker' in navigator){navigator.serviceWorker.register('/sw.js')}</script></body></html>"
    # --- SUPER PRIVADO: limpiar todo ---
    data=re.sub(r"<script.*?</script>", "", data, flags=re.DOTALL|re.IGNORECASE)
    data=re.sub(r"<noscript.*?</noscript>", "", data, flags=re.DOTALL|re.IGNORECASE)
    data=re.sub(r"<iframe.*?</iframe>", "", data, flags=re.DOTALL|re.IGNORECASE)
    data=re.sub(r"<iframe[^>]*>", "", data, flags=re.IGNORECASE)
    data=re.sub(r"on\w+\s*=\s*\"[^\"]*\"", "", data, flags=re.IGNORECASE)
    data=re.sub(r"on\w+\s*=\s*'[^']*'", "", data, flags=re.IGNORECASE)
    data=re.sub(r"<img[^>]*width=[\"']1[\"'][^>]*>", "", data, flags=re.IGNORECASE)
    data=re.sub(r"google-analytics|googletagmanager|facebook\.net|connect\.facebook|tiktok\.com.*pixel|analytics", "", data, flags=re.IGNORECASE)
    aviso="<div style='background:linear-gradient(90deg,#00ff88,#00ccff);color:#000;padding:10px;font-weight:900;font-size:13px;position:fixed;top:0;left:0;right:0;z-index:99;text-align:center'>SUPER PRIVADO - Sin Cookies - Sin Anuncios - Sin Rastreo - By WiloProGaming <a href='/anon' style='color:#000'>Nueva busqueda</a> <a href='/' style='color:#000'>WILO</a></div><div style='height:40px'></div>"
    if es_busqueda:
        aviso+="<div style='background:rgba(0,255,136,.15);padding:12px;border-radius:15px;margin:10px;text-align:center;color:#fff'>SUPER PRIVADO - Resultados para: <b>"+texto+"</b></div>"
    if "<html" not in data.lower():
        data="<html><head><meta charset='utf-8'></head><body style='background:#111;color:#fff;padding:15px;font-family:Arial'>"+data+"<script>if('serviceWorker' in navigator){navigator.serviceWorker.register('/sw.js')}</script></body></html>"
    return aviso+data
