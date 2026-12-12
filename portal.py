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
    import urllib.request, urllib.parse
    texto=(texto or "").strip()
    if not texto:
        return pagina_portal()
    url=es_url(texto)
    if url:
        try:
            req=urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
            data=urllib.request.urlopen(req, timeout=12).read().decode("utf-8", errors="ignore")
            aviso="<div class='top'>WILO PRIVADO - By WiloProGaming <a href='/anon' style='color:#000'>Nueva busqueda</a> <a href='/' style='color:#000'>WILO</a></div><div style='height:35px'></div>"
            return aviso+data
        except Exception:
            pass
    else:
        q=urllib.parse.quote(texto)
        motores=["https://lite.duckduckgo.com/lite/?kp=-2&q="+q,"https://www.bing.com/search?q="+q+"&adlt=off"]
        for motor in motores:
            try:
                req=urllib.request.Request(motor, headers={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120"})
                data=urllib.request.urlopen(req, timeout=12).read().decode("utf-8", errors="ignore")
                if len(data)>1000:
                    aviso="<div class='top'>WILO PRIVADO <a href='/anon' style='color:#000'>Nueva busqueda</a></div><div style='height:35px'></div><div style='background:rgba(0,255,136,.15);padding:12px;border-radius:15px;margin:10px'>Resultados para: <b>"+texto+"</b></div>"
                    return aviso+data
            except Exception:
                continue
    q_url=urllib.parse.quote("https://www.youtube.com/results?search_query="+texto)
    w_url=urllib.parse.quote("https://es.wikipedia.org/wiki/"+texto.replace(" ","_"))
    g_url=urllib.parse.quote("https://www.google.com/search?q="+texto)
    t_url=urllib.parse.quote("https://www.tiktok.com/search?q="+texto)
    return "<html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>WILO PRIVADO</title>"+_css()+"</head><body><div class='top'>WILO PRIVADO - By WiloProGaming <a href='/anon' style='color:#000'>Nueva busqueda</a> <a href='/' style='color:#000'>WILO</a></div><div style='height:45px'></div><div class='logo' style='font-size:32px'>"+texto+"</div><p style='color:#aaa'>Elige donde verlo, todo privado por WILO:</p><div class='caja' style='text-align:left'><a href='/anon-go?q="+q_url+"' style='display:block;background:#ff0000;color:#fff;padding:14px;border-radius:15px;text-decoration:none;font-weight:bold;margin-bottom:10px'>Ver en YouTube - "+texto+"</a><a href='/anon-go?q="+w_url+"' style='display:block;background:#fff;color:#000;padding:14px;border-radius:15px;text-decoration:none;font-weight:bold;margin-bottom:10px'>Wikipedia - "+texto+"</a><a href='/anon-go?q="+g_url+"' style='display:block;background:#4285F4;color:#fff;padding:14px;border-radius:15px;text-decoration:none;font-weight:bold;margin-bottom:10px'>Google - "+texto+"</a><a href='/anon-go?q="+t_url+"' style='display:block;background:#000;color:#fff;border:1px solid #fff;padding:14px;border-radius:15px;text-decoration:none;font-weight:bold'>TikTok - "+texto+"</a></div><br><a href='/anon' style='color:#00ff88'>Nueva busqueda</a></body></html>"
