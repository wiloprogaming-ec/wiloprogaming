# PORTAL PRIVADO WILO - By WiloProGaming - v2 Hermoso + Buscador
import urllib.request, urllib.parse, re

def _css():
    return '''<style>
*{box-sizing:border-box}
body{margin:0;font-family:Arial,sans-serif;background:linear-gradient(180deg,#0f0f1a 0%,#1a0033 50%,#000 100%);color:#fff;min-height:100vh}
.logo{text-align:center;font-size:42px;font-weight:900;margin-top:28px;letter-spacing:1px;background:linear-gradient(90deg,#00ff88,#00ccff,#ff00aa);-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.sub{text-align:center;color:#aaa;font-size:13px;margin:6px 0 20px}
.caja{max-width:480px;margin:0 auto;background:rgba(255,255,255,.08);backdrop-filter:blur(12px);border:1px solid rgba(255,255,255,.15);border-radius:28px;padding:22px;box-shadow:0 20px 50px rgba(0,0,0,.5)}
.caja input{width:100%;padding:16px 18px;border-radius:16px;border:1px solid rgba(255,255,255,.2);background:rgba(0,0,0,.45);color:#fff;font-size:16px;outline:none}
.caja input::placeholder{color:#888}
.caja button{width:100%;margin-top:12px;padding:16px;border:none;border-radius:16px;background:linear-gradient(90deg,#00ff88,#00ccff);color:#000;font-weight:900;font-size:17px;cursor:pointer}
.rapidos{display:flex;gap:12px;margin-top:16px}
.rapidos a{flex:1;text-align:center;padding:16px 8px;border-radius:18px;text-decoration:none;font-weight:900;font-size:16px;color:#fff;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.15)}
.rapidos a:first-child{background:#ff0000}
.rapidos a:last-child{background:#ff6600}
.aviso{max-width:480px;margin:18px auto 0;text-align:center;font-size:12px;line-height:1.6;color:#aaa;background:rgba(0,255,136,.08);border:1px solid rgba(0,255,136,.2);border-radius:16px;padding:12px}
.aviso b{color:#00ff88}
.ayuda{max-width:480px;margin:12px auto 0;text-align:center;font-size:13px;color:#ffcc00;background:rgba(255,204,0,.08);border-radius:14px;padding:10px}
</style>'''

def pagina_portal():
    return "<html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>WILO PRIVADO</title><link rel='manifest' href='/manifest.json'><meta name='theme-color' content='#00ff88'><meta name='mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black-translucent'>"+_css()+"</head><body><div class='logo'>🕶️ WILO PRIVADO</div><div class='sub'>By WiloProGaming - Busca lo que sea, sin que te rastreen</div><div class='caja'><form action='/anon-go' method='get'><input name='q' placeholder='🔍 Busca o pega un link... Ej: wiloprogaming' required><button type='submit'>🚀 BUSCAR PRIVADO</button></form><div class='rapidos'><a href='/wilotube'>▶️ WILO TUBE - Sin Anuncios</a><a href='/musica?yo=wp'>🎵 Musica Libre</a></div></div><div class='aviso'>✅ Sin Cookies &nbsp; ✅ Sin Anuncios &nbsp; ✅ Sin Rastreadores<br><span style='color:#ffcc00'>✅ Sin captcha - Busca tranquilo, WILO</span><br>El sitio ve la IP del servidor WILO, no la tuya.<br>No usar para banco o contraseñas.<br><br>© WiloProGaming</div><br><a href='/' style='color:#00ff88'>⬅ Volver a WILO</a><script>if('serviceWorker' in navigator){navigator.serviceWorker.register('/sw.js')}</script></body></html>"

def es_url(texto):
    t=texto.strip()
    if t.startswith("http://") or t.startswith("https://"):
        return t
    # Si tiene punto y sin espacios, es dominio: youtube.com, google.com
    if "." in t and " " not in t and len(t) < 100:
        return "https://" + t
    return None

def abrir_anonimo(texto):
    import urllib.request, urllib.parse, re
    texto=(texto or "").strip()
    if not texto:
        return pagina_portal()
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
