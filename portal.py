# PORTAL PRIVADO WILO - By WiloProGaming - v2 Hermoso + Buscador
import urllib.request, urllib.parse, re

def _css():
    return "<style>*{box-sizing:border-box}body{margin:0;background:linear-gradient(180deg,#000,#021a0f,#000);color:#fff;font-family:Arial;text-align:center;padding:20px;padding-bottom:60px} .logo{font-size:42px;font-weight:900;background:linear-gradient(90deg,#00ff88,#00ccff);-webkit-background-clip:text;-webkit-text-fill-color:transparent;margin:10px 0 5px} .sub{color:#aaa;font-size:14px;margin-bottom:20px} .caja{background:rgba(255,255,255,.07);border:1px solid rgba(0,255,136,.3);border-radius:25px;padding:20px;max-width:520px;margin:0 auto;box-shadow:0 15px 40px rgba(0,255,136,.2)} input{width:100%;padding:16px;border-radius:30px;border:1px solid #333;background:#111;color:#fff;font-size:16px;outline:none} input:focus{border-color:#00ff88;box-shadow:0 0 20px rgba(0,255,136,.4)} button{margin-top:14px;width:100%;padding:15px;border:none;border-radius:30px;background:linear-gradient(90deg,#00ff88,#00ccff);color:#000;font-weight:900;font-size:16px} .rapidos{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin-top:18px} .rapidos a{background:rgba(255,255,255,.1);color:#fff;padding:9px 14px;border-radius:25px;text-decoration:none;font-size:13px;border:1px solid rgba(255,255,255,.2)} .aviso{margin-top:18px;font-size:12px;color:#888;line-height:1.5} .top{position:fixed;top:0;left:0;right:0;background:#00ff88;color:#000;padding:8px;font-weight:bold;font-size:13px;z-index:99}</style>"

def pagina_portal():
    return "<html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>WILO PRIVADO</title>"+_css()+"</head><body><div class='logo'>🕶️ WILO PRIVADO</div><div class='sub'>By WiloProGaming - Busca lo que sea, sin que te rastreen</div><div class='caja'><form action='/anon-go' method='get'><input name='q' placeholder='🔍 Busca o pega un link... Ej: comandos adb' required><button type='submit'>🚀 BUSCAR PRIVADO</button></form><div class='rapidos'><a href='/anon-go?q="+urllib.parse.quote("youtube")+"'>▶️ YouTube</a><a href='/anon-go?q="+urllib.parse.quote("tiktok")+"'>🎵 TikTok</a><a href='/anon-go?q="+urllib.parse.quote("free fire")+"'>🔥 Free Fire</a><a href='/anon-go?q="+urllib.parse.quote("comandos adb")+"'>📱 Comandos ADB</a><a href='/anon-go?q="+urllib.parse.quote("noticias hoy")+"'>📰 Noticias</a></div></div><div class='aviso'>✅ Sin Cookies &nbsp; ✅ Sin Anuncios &nbsp; ✅ Sin Rastreadores<br>El sitio ve la IP del servidor WILO, no la tuya.<br>No usar para banco o contraseñas.<br><br>© WiloProGaming</div><br><a href='/' style='color:#00ff88'>⬅ Volver a WILO</a></body></html>"

def es_url(texto):
    t=texto.strip()
    if t.startswith("http://") or t.startswith("https://"):
        return t
    # Si tiene punto y sin espacios, es dominio: youtube.com, google.com
    if "." in t and " " not in t and len(t) < 100:
        return "https://" + t
    return None

def abrir_anonimo(texto):
    texto = (texto or "").strip()
    if not texto:
        return pagina_portal()
    url = es_url(texto)
    if not url:
        # Es busqueda, no URL -> buscar en DuckDuckGo privado
        q = urllib.parse.quote(texto)
        url = "https://html.duckduckgo.com/html/?q=" + q
        titulo_busqueda = texto
    else:
        titulo_busqueda = None
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36"})
        data = urllib.request.urlopen(req, timeout=12).read().decode("utf-8", errors="ignore")
        # Quitar scripts de Google / rastreo
        data = re.sub(r"<script[^>]*google[^>]*>.*?</script>", "", data, flags=re.DOTALL|re.IGNORECASE)
        # Si es busqueda, reescribir links de DuckDuckGo para que sigan pasando por WILO
        if titulo_busqueda:
            def _rew(m):
                link = m.group(1)
                # DuckDuckGo usa //duckduckgo.com/l/?uddg=URL
                if "uddg=" in link:
                    real = urllib.parse.unquote(link.split("uddg=")[1].split("&")[0])
                    return 'href="/anon-go?q=' + urllib.parse.quote(real) + '"'
                return m.group(0)
            data = re.sub(r'href="([^"]*duckduckgo[^"]*)"', _rew, data)
            data = re.sub(r'href="//duckduckgo.com[^"]*"', 'href="/anon"', data)
        aviso = "<div class='top'>🕶️ WILO PRIVADO - By WiloProGaming - Sin Cookies - Sin Anuncios &nbsp; <a href='/anon' style='color:#000;text-decoration:underline'>Nueva búsqueda</a> &nbsp; <a href='/' style='color:#000'>WILO</a></div><div style='height:35px'></div>"
        if titulo_busqueda:
            aviso += f"<div style='background:rgba(0,255,136,.15);padding:12px;border-radius:15px;margin:10px'>🔍 Resultados para: <b>{titulo_busqueda}</b></div>"
        # Si la pagina no tiene <body>, envolver
        if "<html" not in data.lower():
            data = "<html><body style='background:#111;color:#fff;padding:15px'>" + data + "</body></html>"
        return aviso + data
    except Exception as e:
        return "<html><head><meta charset='utf-8'></head><body style='background:#000;color:#fff;text-align:center;padding:30px;font-family:Arial'><h1>🕶️ WILO PRIVADO</h1><p>No se pudo abrir:</p><p>" + texto + "</p><p style='color:#888'>" + str(e) + "</p><br><a href='/anon' style='background:#00ff88;color:#000;padding:12px 20px;border-radius:25px;text-decoration:none;font-weight:bold'>🔍 Intentar otra búsqueda</a></body></html>"
