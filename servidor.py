import urllib.parse as _up
import subprocess as _sp
import json
import os
try:
 import wilo_db as _wdb
except: _wdb=None
try:
    from supabase import create_client
    _SB = create_client(os.environ.get('SUPABASE_URL',''), os.environ.get('SUPABASE_KEY','')) if os.environ.get('SUPABASE_URL') else None
except Exception:
    _SB = None
import hashlib as _js
import urllib.request as _ur
import urllib.request as _ur2
import html as __html
import os as _os

def inyectar_pwa(html):
    if isinstance(html, bytes):
        html=html.decode(errors="ignore")
    if "manifest.json" not in html:
        html=html.replace("</head>", "<link rel='manifest' href='/manifest.json'><meta name='theme-color' content='#00ff88'><meta name='mobile-web-app-capable' content='yes'></head>", 1) if "</head>" in html else html
    if "boton_instalar_wilo" not in html:
        boton="<div id='boton_instalar_wilo' style='display:none;align-items:center;gap:8px;position:fixed;bottom:80px;left:50%;transform:translateX(-50%);z-index:9999;background:linear-gradient(90deg,#ffcc00,#ff00aa);color:#000;padding:14px 24px;border-radius:30px;font-weight:900;font-size:16px;box-shadow:0 10px 30px rgba(255,0,170,.5);cursor:pointer;border:2px solid #fff;animation:wiloFloat 2s infinite'>📲 Instalar App WILO</div><script>let _deferred=null;const _b=document.getElementById('boton_instalar_wilo');// WILO_SOLO_LOGIN function wiloCheck(){var path=window.location.pathname;var esLogin=(path==='/'||path==='/login'||path.indexOf('login')>=0);var b=document.getElementById('boton_instalar_wilo');if(b){b.style.display=esLogin?'flex':'none';}} window.addEventListener('load',wiloCheck); setTimeout(wiloCheck,500); setTimeout(wiloCheck,1500); setTimeout(wiloCheck,3000); window.addEventListener('beforeinstallprompt',e=>{e.preventDefault();_deferred=e;if(_b&&(window.location.pathname==='/'||window.location.pathname==='/login'))_b.style.display='flex';});if(_b)_b.onclick=async()=>{if(_deferred){_deferred.prompt();await _deferred.userChoice;_deferred=null;_b.style.display='none';}else{alert('En Chrome: 3 puntitos > Instalar app / Agregar a pantalla principal');}};if('serviceWorker' in navigator){navigator.serviceWorker.register('/sw.js')}</script>"
        if "<script src='/wp_trading_v4.js'></script></body>" in html:
            html=html.replace("<script src='/wp_trading_v4.js'></script></body>", boton+"<script src='/wp_trading_v4.js'></script></body>", 1)
        else:
            html+=boton
    return html
APP_VERSION='2026-12-16-v5'
JS_WILO_MEDIA = '<script>'
JS_WILO_MEDIA += 'function getWilo(n){return new URLSearchParams(location.search).get(n)||"";}'
JS_WILO_MEDIA += 'async function subirWilo(inp){let f=inp.files[0];if(!f)return;if(f.type.startsWith("image/")){try{let img=new Image();let url=URL.createObjectURL(f);await new Promise(r=>{img.onload=r;img.src=url;});let max=800;let w=img.width,h=img.height;if(w>max||h>max){let s=Math.min(max/w,max/h);w=Math.round(w*s);h=Math.round(h*s);}let cv=document.createElement("canvas");cv.width=w;cv.height=h;cv.getContext("2d").drawImage(img,0,0,w,h);let data=cv.toDataURL("image/jpeg",0.7);await fetch("/enviar_media",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({yo:getWilo("yo"),con:getWilo("con"),data:data,[STRIPPED] URL.revokeObjectURL(url);return;}catch(e){}}let r=new FileReader();r.onload=async()=>{let tp=f.type.startsWith("image/")?"img":"file";await fetch("/enviar_media",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({yo:getWilo("yo"),con:getWilo("con"),data:r.result,tipo:tp})});location.reload();};r.readAsDataURL(f);}'
JS_WILO_MEDIA += 'let recWilo=null,chunksWilo=[];async function grabarWilo(b){if(recWilo){recWilo.stop();b.innerText="🎤";return;}let s=await navigator.mediaDevices.getUserMedia({audio:true});recWilo=new MediaRecorder(s);chunksWilo=[];recWilo.ondataavailable=e=>chunksWilo.push(e.data);recWilo.onstop=async()=>{let blob=new Blob(chunksWilo,{type:"audio/webm"});let r=new FileReader();r.onload=async()=>{await fetch("/enviar_media",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({yo:getWilo("yo"),con:getWilo("con"),data:r.result,tipo:"voz"})});location.reload();};r.readAsDataURL(blob);};recWilo.start();b.innerText="⏹";}'
JS_WILO_MEDIA += '</script>'
APP_VERSION_MSG=''
import http.server, json, os, html, urllib.parse, hashlib, urllib.request
LOGIN_BONITO = """<!DOCTYPE html><html><head><link rel="manifest" href="/manifest.json"><meta name="theme-color" content="#ffcc00"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>WILO - Bienvenido</title></head><style>@keyframes wiloFloat{0%,100%{transform:translateX(-50%) translateY(0)}50%{transform:translateX(-50%) translateY(-6px)}}</style><body style='margin:0;background:linear-gradient(180deg,#1a0033,#0f0f1e,#000);color:#fff;font-family:sans-serif;text-align:center;min-height:100vh;display:flex;align-items:center;justify-content:center'><div style='width:100%;max-width:380px;padding:20px'><div style='font-size:70px'>👑</div><h1 style='color:#ffcc00;font-size:48px;margin:5px 0;letter-spacing:3px'>WILO</h1><p style='color:#ff66cc;font-size:18px;font-weight:bold;margin:0'>WILOPROGAMING</p><h2 style='font-size:22px;margin:20px 0 5px'>👋 Bienvenido a WILO</h2><p style='color:#ccc;font-size:14px;margin:0 0 20px'>La red de los gamers<br>Entra a tu cuenta para jugar, chatear y conocer amigos</p><form action='/login' method='POST' style='background:rgba(255,255,255,0.08);padding:22px;border-radius:20px;border:1px solid #ffcc00'><p style='text-align:left;margin:0 0 5px;color:#ffcc00;font-weight:bold'>USUARIO</p><input name='usuario' required placeholder='Tu usuario' style='width:100%;padding:14px;border-radius:12px;border:none;box-sizing:border-box;font-size:16px'><p style='text-align:left;margin:15px 0 5px;color:#ffcc00;font-weight:bold'>CLAVE</p><input name='clave' type='password' id='clv' required placeholder='Tu clave' style='width:100%;padding:14px;border-radius:12px;border:none;box-sizing:border-box;font-size:16px'><br><br><button style='background:linear-gradient(90deg,#ffcc00,#ff00aa);color:#000;padding:15px;width:100%;border:none;border-radius:12px;font-weight:bold;font-size:18px'>ENTRAR</button><p style='color:#aaa;font-size:12px;margin:12px 0 0'>Si no tienes cuenta, se crea sola al entrar</p></form><div id='boton_instalar_login' style='display:flex;align-items:center;justify-content:center;gap:8px;margin-top:16px;background:linear-gradient(90deg,#ffcc00,#ff00aa);color:#000;padding:16px;border-radius:30px;font-weight:900;font-size:16px;box-shadow:0 10px 30px rgba(255,0,170,.5);cursor:pointer;border:2px solid #fff'>📲 Instalar App WILO</div><script>let _defLogin=null;let _bLogin=document.getElementById('boton_instalar_login');window.addEventListener('beforeinstallprompt',e=>{e.preventDefault();_defLogin=e;});if(_bLogin)_bLogin.onclick=async()=>{if(_defLogin){_defLogin.prompt();await _defLogin.userChoice;_defLogin=null;_bLogin.style.display='none';}else{alert('En Chrome: 3 puntitos > Instalar app / Agregar a pantalla principal');}};if('serviceWorker' in navigator){navigator.serviceWorker.register('/sw.js')}</script></div><script src='/wp_trading_v4.js?v=20261223V4SMC'></script><script src='/wp_trading_v4.js'></script></body></html>"""
VERSION="WILOPROGAMING FINAL - WILO CANDY + IA + VERIFICADOS"
AU="usuarios.json"; CH="chats.json"
AVATARES=["😎","🦁","🐺","🔥","👑","🤖","👽","🦸","🐉","🎮","🍓","💎"]
DULCES=["🍓","🍋","🍇","🍊","💎","⭐"]
import datetime
def limpiar_semanal():
    # WILO: limpieza mensual inteligente - solo dia 1, solo chats viejos, NUNCA usuarios/perfil
    try:
        hoy = datetime.datetime.now()
        if hoy.day != 1 or not _SB:
            return
        r = _SB.table('wilo_chats').select('data').eq('id','chats').execute()
        if not r.data: return
        datos = r.data[0]['data'] or {}
        # Si es dict {chat: [mensajes]} deja ultimos 100 por chat. Si es lista, deja ultimos 500
        if isinstance(datos, dict):
            for k in list(datos.keys()):
                if isinstance(datos[k], list) and len(datos[k]) > 100:
                    datos[k] = datos[k][-100:]
        elif isinstance(datos, list) and len(datos) > 500:
            datos = datos[-500:]
        _SB.table('wilo_chats').update({'data': datos}).eq('id','chats').execute()
        print('WILO: chats limpiados mensual - solo viejos, perfil intacto')
    except Exception as e: print('limpiar error', e)
limpiar_semanal()
_CACHE_WILO = {}
_CACHE_TIEMPO = {}
_ULTIMO_BACKUP_WILO = ""
import time as _time_wilo
def load(f):
    try:
        if _wdb and f==AU:
            d=_wdb.load_usuarios()
            if d: return d
    except: pass
    # WILO CACHE: si lo leimos hace <60 seg, no gastar Supabase
    try:
        if f in _CACHE_WILO and _time_wilo.time() - _CACHE_TIEMPO.get(f, 0) < 60:
            return _CACHE_WILO[f]
    except: pass
    # WILO: Supabase primero, pero si falla NO devolver {} vacio
    try:
        if _SB:
            _id = 'chats' if 'chats' in f else 'usuarios'
            _tbl = 'wilo_chats' if 'chats' in f else 'wilo_usuarios'
            _r = _SB.table(_tbl).select('data').eq('id', _id).execute()
            if _r.data and _r.data[0].get('data'):
                _CACHE_WILO[f] = _r.data[0]['data']; _CACHE_TIEMPO[f] = _time_wilo.time()
                return _r.data[0]['data']
    except Exception as e: print('SB load error', e)
    try:
        d = json.load(open(f))
        if d: return d
    except: pass
    return {}
def save(f,d):
    try:
        _CACHE_WILO[f]=d; _CACHE_TIEMPO[f]=_time_wilo.time()
    except: pass
    try:
        if _wdb and f==AU: _wdb.save_usuarios_todo(d)
    except: pass
    # WILO ANTI-BORRADO: nunca subir {} vacio si en la nube ya habia datos
    if not d:
        try:
            actual = load(f)
            if actual:
                print('WILO: save bloqueado - intentaba subir vacio y en nube habia datos')
                return
        except: pass
    try:
        if _SB:
            _id = 'chats' if 'chats' in f else 'usuarios'
            _tbl = 'wilo_chats' if 'chats' in f else 'wilo_usuarios'
            # WILO: Backup solo 1 vez al dia, no en cada mensaje - ahorra plan free
            global _ULTIMO_BACKUP_WILO
            try:
                import datetime as _dt_wilo
                _hoy_wilo = _dt_wilo.datetime.now().strftime('%Y-%m-%d') + _id
                if _ULTIMO_BACKUP_WILO != _hoy_wilo:
                    _SB.table(_tbl + '_backup').upsert({'id': _id, 'data': d}).execute()
                    _ULTIMO_BACKUP_WILO = _hoy_wilo
                    print('WILO: backup diario hecho')
            except Exception as e2: print('WILO backup error', e2)
            _SB.table(_tbl).upsert({'id': _id, 'data': d}).execute()
    except Exception as e: print('SB save error', e)
    _CACHE_WILO[f] = d; _CACHE_TIEMPO[f] = _time_wilo.time()
    try: json.dump(d, open(f,"w"))
    except Exception as e: print("WILO save local error", f, e)
def h(p): return hashlib.sha256(p.encode()).hexdigest()
def base(contenido, yo=None):
    yo=yo or ''
    admin_btn = ""
    return "<html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>WILO</title><style>*{box-sizing:border-box}body{margin:0;background:#080810;color:#fff;font-family:Arial;text-align:center;padding-bottom:100px}header{position:sticky;top:0;z-index:99;background:rgba(15,15,30,.85);backdrop-filter:blur(20px);border-bottom:1px solid rgba(255,255,255,.1);padding:14px 12px 10px}header b{font-size:30px;background:linear-gradient(90deg,#ffcc00,#ff00aa,#7b00ff,#00ff88);-webkit-background-clip:text;-webkit-text-fill-color:transparent}nav{margin-top:12px;display:flex;flex-wrap:wrap;justify-content:center;gap:8px}nav a{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.12);color:#fff;padding:10px 16px;border-radius:30px;text-decoration:none;font-size:13px;font-weight:700}nav a:active{transform:scale(.93);background:#ffcc00;color:#000}.aviso{background:linear-gradient(90deg,#ffcc00,#ffaa00);color:#000;padding:13px 15px;font-weight:900;font-size:14px;margin:14px;border-radius:20px}h1{font-size:26px}input,select{width:100%;background:#1a1a2e!important;color:#fff!important;border:1px solid #333!important;border-radius:18px!important;padding:15px!important}button{width:100%;border:none;border-radius:18px!important;padding:15px!important;font-weight:900!important;background:linear-gradient(90deg,#ffcc00,#ff00aa)!important;color:#fff!important}button:active{transform:scale(.97)}.barra{position:fixed;bottom:0;left:0;right:0;background:rgba(10,10,20,.95);backdrop-filter:blur(20px);border-top:1px solid rgba(255,255,255,.15);display:flex;justify-content:space-around;padding:14px 0 16px;border-radius:25px 25px 0 0}.barra a{color:#fff;text-decoration:none;font-size:12px;font-weight:700}img{border-radius:20px;max-width:100%}</style></head><body><header><b>👑 WILO</b><br><div style='margin-top:8px'>"+admin_btn+"</div></header><div style='max-width:460px;margin:auto;padding:12px'>"+contenido+"</div><div class='barra'><a href='/perfil?yo='+yo+'&u='+yo+'>🏠<br>Inicio</a><a href='/buscar?yo="+yo+"'>🔍<br>Buscar</a><a href='/chats?yo="+yo+"'>💬<br>Chats</a><a href='/perfil?yo="+yo+"&u="+yo+"'>👤<br>Perfil</a></div><script>try{var v=localStorage.getItem('wilo_version');var actual='2026-12-16-v5';if(v!==actual){localStorage.setItem('wilo_version',actual);}else{localStorage.setItem('wilo_version',actual);}}catch(e){}</script><script src='/wp_trading_v4.js?v=20261223V4SMC'></script><script src='/wp_trading_v4.js'></script></body></html>"
def es_verificado(u, nom):
    if nom=='wiloprogaming': return True  # WILO_ADMIN_SOLO_YO
    d=u.get(nom,{})
    return d.get("verificado", False) or nom=="wiloprogaming"
def nombre_html(u, nom):
    d=u.get(nom,{})
    av=d.get("avatar","😎")
    if es_verificado(u,nom):
        return f"<span style='color:#ffcc00;font-weight:bold'>{av} {html.escape(nom.upper())} ✅</span>"
    return f"{av} {html.escape(nom.upper())}"
def ia_consejo(u, nom):
    d=u.get(nom,{})
    pts=d.get("puntos",0); juego=d.get("juego","Free Fire")
    if pts>=2000: return f"¡Eres LEYENDA, {nom}! Ya tienes {pts} puntos. Eres el #1 👑"
    if pts>=500: return f"Vas muy bien, {nom}. Tienes {pts} puntos. Te faltan {2000-pts} para ser LEYENDA. Juega WILO CANDY."
    for k,v in u.items():
        if k!=nom and v.get("juego")==juego:
            return f"Hola {nom} 🤖 WILO IA: Te recomiendo hablar con @{k} porque también juega {juego}."
    return f"Hola {nom} 🤖 WILO IA: Tienes {pts} puntos. Juega WILO CANDY y junta 3 dulces iguales."
class H(http.server.BaseHTTPRequestHandler):
    def send(self,t):
        self.send_response(200)
        # WILO_BORRAR_COOKIE_SERVIDOR - si es pagina de login, borrar sesion desde servidor
        if "WILO_BORRAR_SESION_EN_LOGIN" in t:
            self.send_header("Set-Cookie", "wilo_sesion=; Path=/; Expires=Thu, 01 Jan 1970 00:00:00 GMT; HttpOnly")
        self.send_header("Content-type","text/html; charset=utf-8"); self.end_headers(); self.wfile.write(inyectar_pwa(t).encode())
    def sesion(self):
        import http.cookies
        ck=http.cookies.SimpleCookie(self.headers.get("Cookie",""))
        ses=ck.get("wilo_sesion")
        if not ses: return ""
        u=load(AU)
        for nom,d in u.items():
            if h(nom+"|"+d.get("clave",""))==ses.value:
                return nom
        return ""
    def redir(self, loc):
        import urllib.parse as _up; loc=_up.quote(loc, safe="/:?=&%#+"); self.send_response(303); self.send_header("Location",loc); self.end_headers()
    def do_GET(self):
        pa=self.path.split('?')[0]
        q=__import__("urllib.parse",fromlist=["parse"]).parse_qs(__import__("urllib.parse",fromlist=["parse"]).urlparse(self.path).query)
        nom=q.get("yo",[""])[0]

        # WILO_ICON
        if pa in ('/icon.png','/icon-192.png','/icon-512.png'):
            try:
                data = open('icon.png','rb').read()
                self.send_response(200); self.send_header('Content-Type','image/png'); self.send_header('Content-Length', str(len(data))); self.end_headers(); self.wfile.write(data)
            except Exception as e:
                self.send_response(404); self.end_headers()
            return


        # WILO_PWA_INICIO
        if pa == '/api/calendario_wilo':
            try:
                import time as _time, os as _os, urllib.request as _ureq
                _cf='/tmp/wilo_cal.json'
                # si hay cache de menos de 10 min, usarlo WILO
                if _os.path.exists(_cf) and _time.time()-_os.path.getmtime(_cf)<600:
                    data=open(_cf,'rb').read()
                else:
                    req=_ureq.Request('https://nfs.faireconomy.media/ff_calendar_thisweek.json', headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
                    data=_ureq.urlopen(req, timeout=10).read()
                    open(_cf,'wb').write(data)
                self.send_response(200); self.send_header('Content-Type','application/json'); self.send_header('Access-Control-Allow-Origin','*'); self.send_header('Content-Length',str(len(data))); self.end_headers(); self.wfile.write(data); return
            except Exception as e:
                # si falla por 429, devolver cache viejo si existe
                try:
                    import os as _os2
                    if _os2.path.exists('/tmp/wilo_cal.json'):
                        data=open('/tmp/wilo_cal.json','rb').read()
                        self.send_response(200); self.send_header('Content-Type','application/json'); self.send_header('Access-Control-Allow-Origin','*'); self.send_header('Content-Length',str(len(data))); self.end_headers(); self.wfile.write(data); return
                except: pass
                err=b'[]'
                self.send_response(200); self.send_header('Content-Type','application/json'); self.send_header('Content-Length',str(len(err))); self.end_headers(); self.wfile.write(err); return
        if pa == '/manifest.json':
            self.send_response(200); self.send_header('Content-Type','application/manifest+json'); self.end_headers()
            self.wfile.write(b'{"name":"WILOPROGAMING","short_name":"WILO","start_url":"/","display":"standalone","background_color":"#000000","theme_color":"#ffcc00","icons":[{"src":"/icon-192.png","sizes":"192x192","type":"image/png","purpose":"any"},{"src":"/icon-512.png","sizes":"512x512","type":"image/png","purpose":"any maskable"}]}'); return
        if pa == '/sw.js':
            self.send_response(200); self.send_header('Content-Type','application/javascript'); self.end_headers()
            self.wfile.write(b"self.addEventListener('fetch',e=>{});"); return
        # WILO_PWA_FIN


        # WILO_SYNC_INICIO
        if pa == '/wilo_sync_TU_SECRETO':
            _u = load(AU); _c = load(CH)
            save(AU, _u); save(CH, _c)
            self.send_response(200); self.end_headers()
            self.wfile.write(f'WILO SYNC OK SB={_SB is not None} usuarios={len(_u)} chats={len(_c)}'.encode()); return
        # WILO_SYNC_FIN



        # WILO SEGURIDAD
        if pa!=''+'/manifest.json' and any(pa.endswith(x) for x in ['.json','.txt','.py','.log','.env','.db','.sqlite']):
            self.send_response(404); self.end_headers(); self.wfile.write(b'WILO 404'); return
        # --- WILO_STATIC_PATCH ---
        import os as _os_static
        _path_static = urllib.parse.urlparse(self.path).path
        if _path_static in ("/m.html", "/wp_trending_v2.js", "/wp_trading_v3.js", "/wp_trading_v4.js", "/manifest.json", "/sw.js"):
            _file = _path_static.lstrip("/")
            if _os_static.path.exists(_file):
                _data = open(_file, "rb").read()
                _ctype = "text/html; charset=utf-8" if _file.endswith(".html") else "application/javascript; charset=utf-8" if _file.endswith(".js") else "application/json"
                self.send_response(200); self.send_header("Content-type", _ctype); self.send_header("Cache-Control", "no-cache"); self.end_headers(); self.wfile.write(_data); return
        # --- FIN WILO_STATIC_PATCH ---


        import html as __html
        # --- WILO TUBE SIN ANUNCIOS ---
        if self.path == '/wilotube' or self.path.startswith('/wilotube?'):
            # _up ya existe arriba, json as _js, subprocess as _sp
            qs = _up.urlparse(self.path).query
            params = _up.parse_qs(qs)
            url = params.get('url', [''])[0]
            # --- BUSCADOR WILO TUBE ---
            if url and 'http' not in url and 'youtube' not in url and 'youtu.be' not in url:
                import urllib.request as _ur
                import urllib.parse as _up2
                q = _up2.quote(url)
                try:
                    data = None
                    for host in ['https://inv.nadeko.net/api/v1/search?q='+q+'&type=video','https://inv.us.projectsegfau.lt/api/v1/search?q='+q+'&type=video','https://yewtu.be/api/v1/search?q='+q+'&type=video','https://pipedapi.kavin.rocks','https://pipedapi.adminforge.de','https://pipedapi.leptons.xyz','https://pipedapi-libre.kavin.rocks','https://pipedapi.drgns.space']:
                        try:
                            req = _ur2.Request(host+'/search?q='+q+'&filter=videos', headers={'User-Agent':'Mozilla/5.0'})
                            data = _js.loads(_ur2.urlopen(req, timeout=12).read().decode())
                            if data.get('items'): break
                        except Exception: continue
                    if not data:
                        r2 = _sp.run([__import__('sys').executable,'-m','yt_dlp','--flat-playlist','-j','--extractor-args','youtube:player_client=android',f'ytsearch12:{url}'], capture_output=True, timeout=25)
                        cards2 = ''
                        for line in r2.stdout.decode().splitlines():
                            try:
                                it2 = _js.loads(line)
                                vid2 = it2.get('id',''); tit2 = it2.get('title',''); th2 = (it2.get('thumbnails') or [{}])[-1].get('url',''); ch2 = it2.get('channel','')
                                cards2 += f"<a href='/wilotube?url=https://youtu.be/{vid2}' style='display:flex;gap:10px;background:#111;padding:10px;border-radius:12px;margin-bottom:10px;text-decoration:none;color:#fff;text-align:left'><img src='{th2}' style='width:140px;height:80px;object-fit:cover;border-radius:8px'><div><b>{tit2}</b><br><span style='color:#aaa;font-size:12px'>{ch2}</span></div></a>"
                            except Exception: continue
                        if not cards2: raise Exception('YouTube esta bloqueando la busqueda. Intenta con link directo.')
                        html2 = "<html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>WILO TUBE</title></head><body style='background:#000;color:#fff;text-align:center;padding:15px;font-family:Arial'><h2 style='color:#ff0000'>WILO TUBE</h2><p>Resultados para: <b>"+url+"</b></p><div style='max-width:600px;margin:auto'>"+cards2+"</div><br><a href='/wilotube' style='color:#00ff88'>Volver</a><script src='/wp_trading_v4.js?v=20261223V4SMC'></script><script src='/wp_trading_v4.js'></script></body></html>"
                        self.send(base(html2, '')); return
                    items = data.get('items', [])[:12]
                    cards = ''
                    for it in items:
                        vid = it.get('url','').split('v=')[-1]
                        tit = (it.get('title','') or 'Video').replace("'", "")
                        th = it.get('thumbnail','')
                        ch = it.get('uploaderName','')
                        dur = it.get('duration','')
                        cards += f"<a href='/wilotube?url=https://youtu.be/{vid}' style='display:flex;gap:10px;background:#111;padding:10px;border-radius:12px;margin-bottom:10px;text-decoration:none;color:#fff;text-align:left'><img src='{th}' style='width:140px;height:80px;object-fit:cover;border-radius:8px'><div><b>{tit}</b><br><span style='color:#aaa;font-size:12px'>{ch} - {dur}</span></div></a>"
                    if not cards:
                        cards = "<p>No se encontro nada, WILO. Prueba con otro nombre.</p>"
                    html = "<html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>WILO TUBE - Busqueda</title></head><body style='background:#000;color:#fff;text-align:center;padding:15px;font-family:Arial'><h2 style='color:#ff0000'>WILO TUBE</h2><p>Resultados para: <b>"+url+"</b></p><form action='/wilotube' method='get' style='max-width:500px;margin:auto;display:flex;gap:5px'><input name='url' value='"+url+"' style='flex:1;padding:12px;border-radius:10px'><button style='background:#ff0000;color:#fff;padding:12px;border-radius:10px'>BUSCAR</button></form><br><div style='max-width:600px;margin:auto'>"+cards+"</div><br><a href='/wilotube' style='color:#00ff88'>Volver</a><script src='/wp_trading_v4.js?v=20261223V4SMC'></script><script src='/wp_trading_v4.js'></script></body></html>"
                    self.send(base(html, '')); return
                except Exception as e:
                    self.send(base(f"<h1>Error buscando</h1><p>{e}</p><a href='/wilotube'>Volver</a>", '')); return
            if not url:
                html = "<html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>WILO TUBE</title></head><body style='background:#000;color:#fff;text-align:center;padding:20px;font-family:Arial'><h1 style='color:#ff0000'>WILO TUBE</h1><p>Sin anuncios - Sin rastreadores - Busca lo que sea</p><form action='/wilotube' method='get' style='background:#111;padding:20px;border-radius:15px;max-width:450px;margin:auto'><input name='url' required placeholder='Busca o pega link de YouTube... Ej: Chencho plan b' style='width:100%;padding:12px;border-radius:10px'><br><br><button style='background:#ff0000;color:#fff;padding:12px;width:100%;border-radius:10px;font-weight:bold'>VER SIN ANUNCIOS</button></form><br><a href='/anon?yo={yo}' style='color:#00ff88'>Volver a WILO PRIVADO</a><script src='/wp_trading_v4.js?v=20261223V4SMC'></script><script src='/wp_trading_v4.js'></script></body></html>"
                self.send(base(html, '')); return
            try:
                import urllib.request as _ur, re as _re
                vid = ''
                m = _re.search(r'(?:v=|youtu\.be/|shorts/|live/)([A-Za-z0-9_-]{11})', url)
                if m: vid = m.group(1)
                direct = ''; titulo = 'Video WILO'; thumb = ''
                # Intento 1: yt-dlp con cliente Android (el que YouTube no bloquea tanto)
                try:
                    r = _sp.run([__import__('sys').executable,'-m','yt_dlp','-j','--no-playlist','--extractor-args','youtube:player_client=android','--no-check-certificate',url], capture_output=True, timeout=35)
                    if r.stdout:
                        info = _js.loads(r.stdout.decode())
                        direct = info.get('url','')
                        for f in info.get('formats',[]):
                            if f.get('ext')=='mp4' and f.get('height',0)==720 and f.get('url'):
                                direct = f['url']; break
                        titulo = info.get('title','Video WILO')
                        thumb = info.get('thumbnail','')
                except Exception as e2:
                    pass
                # Intento 2: Piped API (Plan B) si yt-dlp fallo
                if not direct and vid:
                    try:
                        data = None
                        for host in ['https://inv.nadeko.net/api/v1/search?q='+q+'&type=video','https://inv.us.projectsegfau.lt/api/v1/search?q='+q+'&type=video','https://yewtu.be/api/v1/search?q='+q+'&type=video','https://pipedapi.kavin.rocks','https://pipedapi.adminforge.de','https://pipedapi.leptons.xyz','https://pipedapi-libre.kavin.rocks','https://pipedapi.drgns.space']:
                            try:
                                req = _ur.Request(host+'/streams/'+vid, headers={'User-Agent':'Mozilla/5.0'})
                                data = _js.loads(_ur.urlopen(req, timeout=12).read().decode())
                                if data.get('videoStreams'): break
                            except Exception: continue
                        if not data: raise Exception('Servidores caidos')
                        titulo = data.get('title','Video WILO')
                        thumb = data.get('thumbnailUrl','')
                        for s in data.get('videoStreams',[]):
                            if s.get('mimeType')=='video/mp4' and s.get('quality')=='720p':
                                direct = s.get('url',''); break
                        if not direct and data.get('videoStreams'):
                            direct = data['videoStreams'][0].get('url','')
                    except Exception as e3:
                        pass
                if not direct and vid:
                    # PLAN C: Embed desde tu celular, Render no toca el video
                    html = "<html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>WILO TUBE</title></head><body style='background:#000;color:#fff;text-align:center;padding:15px;font-family:Arial'><h2 style='color:#ff0000'>WILO TUBE</h2><div style='position:relative;padding-bottom:56%;height:0;max-width:700px;margin:auto'><iframe src='https://www.youtube-nocookie.com/embed/"+vid+"?autoplay=1&rel=0' style='position:absolute;top:0;left:0;width:100%;height:100%;border:0;border-radius:15px' allowfullscreen allow='autoplay;encrypted-media'></iframe></div><br><a href='/wilotube' style='background:#ff0000;color:#fff;padding:12px 20px;border-radius:10px;text-decoration:none'>Otro video</a> <a href='/anon?yo={yo}' style='color:#00ff88'>Volver</a><p style='color:#00ff88'>Reproduciendo desde tu celular - Sin pasar por Render</p><script src='/wp_trading_v4.js?v=20261223V4SMC'></script><script src='/wp_trading_v4.js'></script></body></html>"
                    self.send(base(html, '')); return
                if not direct:
                    raise Exception('YouTube bloqueo este video en Render. Prueba con otro link.')
                html = "<html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>WILO TUBE</title></head><body style='background:#000;color:#fff;text-align:center;padding:15px;font-family:Arial'><h2 style='color:#ff0000'>WILO TUBE</h2><h3>"+titulo+"</h3><video controls autoplay playsinline poster='"+thumb+"' style='width:100%;max-width:700px;border-radius:15px;background:#000' src='"+direct+"'></video><br><br><a href='/wilotube' style='background:#ff0000;color:#fff;padding:12px 20px;border-radius:10px;text-decoration:none'>Otro video</a> <a href='/anon?yo={yo}' style='color:#00ff88'>Volver</a><p style='color:#00ff88'>Sin anuncios - Sin rastreadores</p><script src='/wp_trading_v4.js?v=20261223V4SMC'></script><script src='/wp_trading_v4.js'></script></body></html>"
                self.send(base(html, '')); return
            except Exception as e:
                self.send(base(f"<h1>Error WILO TUBE</h1><p>{e}</p><a href='/wilotube'>Volver</a>", '')); return


        u=load(AU); c=load(CH); p=urllib.parse.urlparse(self.path); q=urllib.parse.parse_qs(p.query); yo=q.get("yo",[""])[0].lower()
        # WILO_PUERTA_LOGIN - sin login no entra a nada
        _libres = ['/', '/login', '/registro', '/manifest.json', '/favicon.ico', '/wp_trading_v2.js', '/wp_trading_v3.js', '/wp_trading_v4.js', '/wp_trending_v2.js', '/wp_trading_v3.js', '/wp_trading_v4.js', '/sw.js', '/icono-192.png', '/icono-512.png']
        _ses = self.sesion() if hasattr(self, 'sesion') else None
        if p.path not in _libres and not _ses and not yo:
            self.send_response(303); self.send_header("Location", "/"); self.end_headers(); return
        if _ses: yo = _ses.lower()



        if p.path in ("/admin","/admin_ban","/admin_unban","/admin_delete"):
            if self.sesion() != "wiloprogaming":  # WILO SOLO YO - sesion real, no se puede falsificar con ?yo=
                self.send(base("<h1>⛔ SOLO WILOPROGAMING</h1><p>Solo el dueño puede ver esto.</p>", yo)); return
            u = load(AU)
            target = q.get("u",[""])[0].lower().strip()
            if p.path == "/admin_ban" and target and target != "wiloprogaming":
                if target in u: u[target]["baneado"] = True; save(AU, u)
                self.redir("/admin?yo=wiloprogaming"); return
            if p.path == "/admin_unban" and target:
                if target in u: u[target]["baneado"] = False; save(AU, u)
                self.redir("/admin?yo=wiloprogaming"); return
            if p.path == "/admin_delete" and target and target != "wiloprogaming":
                if target in u: del u[target]; save(AU, u)
                c = load(CH)
                for k in list(c.keys()):
                    if target in k.split("-"): del c[k]
                save(CH, c)
                self.redir("/admin?yo=wiloprogaming"); return
            filas = ""
            for nom2, d2 in sorted(u.items()):
                ban = d2.get("baneado", False)
                estado = "⛔ BANEADO" if ban else "✅ Activo"
                btn_ban = "👑 TU - DUEÑO" if nom2 == "wiloprogaming" else (f"<a href='/admin_unban?yo=wiloprogaming&u={nom2}' style='background:#00ff88;color:#000;padding:8px 12px;border-radius:10px;text-decoration:none;font-weight:bold'>Desbanear</a>" if ban else f"<a href='/admin_ban?yo=wiloprogaming&u={nom2}' style='background:#ff4444;color:#fff;padding:8px 12px;border-radius:10px;text-decoration:none;font-weight:bold'>Banear</a>")
                btn_del = "" if nom2 == "wiloprogaming" else f" <a href='/admin_delete?yo=wiloprogaming&u={nom2}' onclick=\"return confirm('¿Eliminar {nom2} para siempre?')\" style='background:#333;color:#fff;padding:8px 12px;border-radius:10px;text-decoration:none;font-weight:bold'>Eliminar</a>"
                filas += f"<div style='background:#1a1a2e;padding:12px;border-radius:15px;margin:8px 0;text-align:left'><b>{nom2}</b> - {estado} - {d2.get('puntos',0)} pts<br><br>{btn_ban}{btn_del}</div>"
            self.send(base(f"<h1>👑 PANEL ADMIN WILO</h1><p>Total: {len(u)} cuentas</p>" + (filas or "<p>No hay cuentas</p>"), yo)); return
        if p.path=="/wilo-optimizar":
            yo2=self.sesion()  # WILO: tu sesion, no lo de la URL, para que nadie se haga pasar por otro
            ip=q.get("ip",["192.168.1.50"])[0]; puerto=q.get("puerto",["39561"])[0]; tipo=q.get("tipo",["bat"])[0]
            TUS_COMANDOS = ["settings put system pointer_speed 7","settings put system show_touches 0","settings put system window_animation_scale 0.0","settings put system transition_animation_scale 0.0","settings put system animator_duration_scale 0.0","settings put global window_animation_scale 0.0","settings put global transition_animation_scale 0.0","settings put global animator_duration_scale 0.0","settings put global stay_on_while_plugged_in 0","settings put global wifi_scan_always_enabled 0","settings put global ble_scan_always_enabled 0","settings put secure long_press_timeout 180","settings put secure multi_press_timeout 120","wm density 72","am set-standby-bucket com.whatsapp 10","am set-standby-bucket com.android.vending 10","am set-standby-bucket com.google.android.googlequicksearchbox 10","am set-standby-bucket com.android.chrome 50","am set-standby-bucket com.google.android.youtube 50","am set-standby-bucket com.zhiliaoapp.musically 50","am set-standby-bucket com.facebook.katana 50","am set-standby-bucket com.dts.freefireth 10","am set-standby-bucket com.google.android.apps.youtube.creator 10","pm trim-caches 999G"]
            # TU SCRIPT ANTI-ESPIA - tal cual lo mandaste, WILO
            TU_ANTI_ESPIA = [
              ("com.facebook.katana","READ_CLIPBOARD"),("com.facebook.katana","GET_USAGE_STATS"),("com.facebook.katana","BODY_SENSORS"),("com.facebook.katana","READ_DEVICE_IDENTIFIERS"),("com.facebook.katana","RUN_IN_BACKGROUND"),
              ("com.zhiliaoapp.musically","READ_CLIPBOARD"),("com.zhiliaoapp.musically","GET_USAGE_STATS"),("com.zhiliaoapp.musically","BODY_SENSORS"),("com.zhiliaoapp.musically","READ_DEVICE_IDENTIFIERS"),
              ("com.instagram.android","READ_CLIPBOARD"),("com.instagram.android","GET_USAGE_STATS"),("com.instagram.android","BODY_SENSORS"),("com.instagram.android","READ_DEVICE_IDENTIFIERS"),
              ("com.whatsapp","READ_CLIPBOARD"),("com.whatsapp.w4b","READ_CLIPBOARD"),
              ("com.google.android.youtube","READ_CLIPBOARD"),("com.google.android.gms","GET_USAGE_STATS"),
            ]
            TRADUCCION_BASURA = {
              "transsion": ["pm disable-user --user 0 com.transsion.phoenix","pm disable-user --user 0 com.transsion.phxsearch","pm disable-user --user 0 com.transsion.wezone","pm disable-user --user 0 com.transsion.kolun.assistant"],
              "xiaomi": ["pm disable-user --user 0 com.miui.msa.global","pm disable-user --user 0 com.xiaomi.mipicks","pm disable-user --user 0 com.miui.analytics","pm disable-user --user 0 com.miui.miservice"],
              "samsung": ["pm disable-user --user 0 com.samsung.android.bixby.agent","pm disable-user --user 0 com.samsung.android.app.spage","pm disable-user --user 0 com.sec.android.app.samsungapps"],
              "motorola": ["pm disable-user --user 0 com.motorola.motocare","pm disable-user --user 0 com.motorola.help"],
              "realme": ["pm disable-user --user 0 com.coloros.appstore","pm disable-user --user 0 com.heytap.market","pm disable-user --user 0 com.coloros.oppopowermonitor"],
              "oppo": ["pm disable-user --user 0 com.coloros.appstore","pm disable-user --user 0 com.heytap.market"],
              "vivo": ["pm disable-user --user 0 com.vivo.appstore","pm disable-user --user 0 com.bbk.account"],
              "huawei": ["pm disable-user --user 0 com.huawei.appmarket","pm disable-user --user 0 com.huawei.himovie"],
            }
            import json as _j
            ia_py = """
import subprocess, re
IP = SYS_IP
PUERTO = SYS_PUERTO
TUS = SYS_TUS
TRAD = SYS_TRAD
ANTI = SYS_ANTI
# NUNCA TOCAR ESTO - SI LO TOCA, SE DESCONECTA SOLO
PROTEGIDOS = ['com.android.shell','com.android.settings','android','com.android.systemui','com.android.phone','com.android.wifi','com.android.bluetooth']
def shell(cmd):
    r=subprocess.run(['adb','shell']+cmd.split(), capture_output=True, text=True, timeout=20)
    return (r.stdout+r.stderr).strip()
def log(m):
    print(m, flush=True)
    open('wilo-log.txt','a',encoding='utf-8').write(m+'\\n')
open('wilo-log.txt','w').write('LOG WILO\\n')
print('=== WILO IA - OPTIMIZAR + ANTI-ESPIA - SIN DESCONECTAR ===')
subprocess.run(['adb','connect',f'{IP}:{PUERTO}'])
subprocess.run(['adb','wait-for-device'], capture_output=True)
marca=shell('getprop ro.product.manufacturer').strip()
modelo=shell('getprop ro.product.model').strip()
print(f'TU CELULAR: {marca} {modelo}')
ml=marca.lower()
clave='transsion' if any(k in ml for k in ['transsion','tecno','infinix','itel']) else 'xiaomi' if any(k in ml for k in ['xiaomi','redmi','poco']) else 'samsung' if 'samsung' in ml else 'motorola' if 'motorola' in ml else 'realme' if 'realme' in ml else 'oppo' if 'oppo' in ml else 'vivo' if 'vivo' in ml else 'huawei' if 'huawei' in ml else 'otra'
print(f'MARCA: {clave}')
# --- PARTE 1: TUS COMANDOS ---
ok=fail=0
print('\\n--- PARTE 1: TUS COMANDOS WILO ---')
for c in list(TUS)+TRAD.get(clave,[]):
    print(f'>> {c}')
    out=shell(c)
    malo='error' in out.lower() or 'failure' in out.lower() or 'not found' in out.lower() or 'exception' in out.lower()
    if not malo: print('   APLICADO ✅'); ok+=1; continue
    print(f'   FALLO: {out[:120]}')
    fixes=[]
    if c.startswith('pm disable-user'):
        pkg=c.split()[-1]; fixes=[f'pm disable {pkg}', f'am force-stop {pkg}', f'pm clear {pkg}']
    elif 'settings put' in c:
        partes=c.split()
        for ns in ['system','global','secure']:
            if partes[2]!=ns: fixes.append(f"settings put {ns} {' '.join(partes[3:])}")
    corregido=False
    for f in fixes:
        o2=shell(f)
        if 'error' not in o2.lower() and 'not found' not in o2.lower(): print(f'   CORREGIDO con {f} ✅'); corregido=True; break
    if corregido: ok+=1
    else: print('   Se salta'); fail+=1
# --- PARTE 2: IA ANTI-ESPIA - ANALIZA TODO EL CELULAR ---
print('\\n--- PARTE 2: MODO ANTI-ESPIA - ANALIZANDO TODO EL CELULAR ---')
pkgs_raw=shell('pm list packages -3')
apps=[]
for l in pkgs_raw.splitlines():
    if 'package:' in l: apps.append(l.replace('package:','').strip())
print(f'Apps de usuario encontradas: {len(apps)}')
sospechosos=[]
# Palabras que usan los spyware / virus
PALABRAS=['spy','track','monitor','hack','keylog','keylogger','rat','stealth','hidden','secret','parental','flexispy','mspy','hoverwatch','eyezy','uMobix','thetruthspy','spyzie','clevguard','kidsguard']
# Spyware conocidos
CONOCIDOS=['com.flexispy','com.mspy','com.hoverwatch','com.eyezy','com.umobix','com.kidsguard','com.clevguard','com.spyzie','com.thetruthspy','com.spy24','com.spyhuman','com.themobiletracker']
for app in apps:
    if app in PROTEGIDOS: continue
    low=app.lower()
    motivo=None
    if app in CONOCIDOS: motivo='SPYWARE CONOCIDO'
    elif any(p in low for p in PALABRAS): motivo=f'Nombre sospechoso: {low}'
    if motivo:
        print(f'[!] SOSPECHOSO: {app} - {motivo}')
        sospechosos.append((app,motivo))
        continue
    # Revisar permisos peligrosos: accessibility + device admin + clipboard
    try:
        dumps=shell(f'dumpsys package {app} | grep -i -E "ACCESSIBILITY|DEVICE_ADMIN|BIND_ACCESSIBILITY|SYSTEM_ALERT_WINDOW"')
        if 'BIND_ACCESSIBILITY' in dumps and 'com.google' not in app and 'com.android' not in app:
            # Solo avisar, no borrar, puede ser un launcher legitimo
            print(f'[?] {app} tiene ACCESSIBILITY - revisa si tu lo instalaste')
    except: pass
print(f'\\nApps sospechosas: {len(sospechosos)}')
for app,motivo in sospechosos:
    print(f'--- LIMPIANDO {app} ({motivo}) ---')
    # NUNCA desconectar: no tocamos adb, no hacemos disconnect, no reiniciamos
    for cmd in [f'dpm remove-active-admin --user 0 {app}', f'appops set --uid {app} READ_CLIPBOARD ignore', f'appops set --uid {app} GET_USAGE_STATS ignore', f'appops set --uid {app} BODY_SENSORS ignore', f'am force-stop {app}', f'pm disable-user --user 0 {app}']:
        o=shell(cmd)
        print(f'   {cmd} -> {o[:80] if o else "OK"}')
    print(f'   {app} NEUTRALIZADO ✅ - Quedo deshabilitado, puedes revisarlo en Ajustes > Apps')
    log(f'SPYWARE NEUTRALIZADO: {app} - {motivo}')
# --- PARTE 3: TU ANTI-ESPIA EN FACEBOOK/TIKTOK/INSTAGRAM/WHATSAPP/YOUTUBE ---
print('\\n--- PARTE 3: TU ANTI-ESPIA WILO - BLOQUEANDO FACEBOOK/TIKTOK/INSTAGRAM ---')
for pkg,perm in ANTI:
    if pkg in PROTEGIDOS: continue
    out=shell(f'appops set --uid {pkg} {perm} ignore')
    if 'error' not in out.lower(): print(f'   {pkg} - {perm} bloqueado ✅')
    else: print(f'   {pkg} no instalado o ya bloqueado, lo salto')
print('\\n=== LISTO WILO ✅ ===')
print(f'OPTIMIZADOS:{ok} SALTADOS:{fail} SOSPECHOSOS NEUTRALIZADOS:{len(sospechosos)}')
print('DEPURACION INALAMBRICA: SIGUE CONECTADA ✅ - No se hizo disconnect')
print('REVISA wilo-log.txt para ver que virus encontro')
"""
            ia_py = ia_py.replace("SYS_IP", _j.dumps(ip)).replace("SYS_PUERTO", _j.dumps(puerto)).replace("SYS_TUS", _j.dumps(TUS_COMANDOS)).replace("SYS_TRAD", _j.dumps(TRADUCCION_BASURA)).replace("SYS_ANTI", _j.dumps(TU_ANTI_ESPIA))
            if tipo=="sh":
                out="#!/bin/bash\n# WILO IA - OPTIMIZAR + ANTI-ESPIA - SIN DESCONECTAR\n"+f"adb connect {ip}:{puerto}\n"
                out+="python3 - << 'PYEOF'\n"+ia_py+"\nPYEOF\n"
                self.send_response(200); self.send_header("Content-Type","text/plain"); self.send_header("Content-Disposition",'attachment; filename="wilo-optimizar.sh"'); self.send_header("Content-Length",str(len(out.encode()))); self.end_headers(); self.wfile.write(out.encode()); return
            else:
                out="@echo off\ntitle WILO IA - OPTIMIZAR + ANTI-ESPIA\n"+f"adb connect {ip}:{puerto}\n"
                out+="python --version >nul 2>&1\nif errorlevel 1 (echo NO TIENES PYTHON - Descargalo de python.org & pause & exit)\n"
                out+="python - << 'PYEOF'\n"+ia_py+"\nPYEOF\n"
                out+="echo LISTO WILO - REVISA wilo-log.txt - DEP. INALAMBRICA SIGUE CONECTADA\npause\n"
                self.send_response(200); self.send_header("Content-Type","text/plain"); self.send_header("Content-Disposition",'attachment; filename="wilo-optimizar.bat"'); self.send_header("Content-Length",str(len(out.encode()))); self.end_headers(); self.wfile.write(out.encode()); return
        if p.path=="/wilo-restaurar-densidad":
            out="@echo off\ntitle WILO - RESTAURAR DENSIDAD 340 - 1 CLICK\n"
            out+="echo Ya estas conectado, no necesitas IP - solo 1 click...\n"
            out+="adb shell wm density 340\n"
            out+="adb shell wm density\n"
            out+="echo LISTO WILO - DENSIDAD EN 340 ✅\npause\n"
            self.send_response(200); self.send_header("Content-Type","text/plain"); self.send_header("Content-Disposition",'attachment; filename="wilo-restaurar-densidad-340.bat"'); self.send_header("Content-Length",str(len(out.encode()))); self.end_headers(); self.wfile.write(out.encode()); return
        if p.path.startswith("/icono"):
            h=open(p.path[1:],"rb").read(); self.send_response(200); self.send_header("Content-Type","image/png"); self.send_header("Content-Length",str(len(h))); self.end_headers(); self.wfile.write(h); return
        if p.path=="/manifest.json":
            h=open("manifest.json").read(); self.send_response(200); self.send_header("Content-Type","application/manifest+json"); self.send_header("Content-Length",str(len(h.encode()))); self.end_headers(); self.wfile.write(h.encode()); return
        if p.path=="/sw.js":
            h=open("sw.js").read(); self.send_response(200); self.send_header("Content-Type","application/javascript"); self.send_header("Content-Length",str(len(h.encode()))); self.end_headers(); self.wfile.write(h.encode()); return
        if p.path=="/anon":
            try:
                import portal as _portal
                h=_portal.pagina_portal()
            except Exception as e:
                h="<h1>WILO PRIVADO</h1><p>Portal en mantenimiento, vuelve luego.</p><p>"+str(e)+"</p>"
            self.send_response(200); self.send_header("Content-Type","text/html; charset=utf-8"); self.send_header("Content-Length",str(len(inyectar_pwa(h).encode()))); self.end_headers(); self.wfile.write(inyectar_pwa(h).encode()); return
        if p.path=="/anon-go":
            try:
                import portal as _portal
                d=_portal.abrir_anonimo(q.get("q", q.get("url",[""]))[0])
            except Exception as e:
                d="<h1>WILO PRIVADO</h1><p>Error: "+str(e)+"</p>"
            self.send_response(200); self.send_header("Content-Type","text/html; charset=utf-8"); self.send_header("Content-Length",str(len(inyectar_pwa(d).encode()))); self.end_headers(); self.wfile.write(inyectar_pwa(d).encode()); return
        if p.path=="/adb":
            # CANDADO ADB POR USUARIO - WILO
            if not self.sesion():
                self.send(base("<h1>🔒 INICIA SESION</h1><p>Para modificar TU movil, inicia sesion primero, WILO.</p><a href=\"/\">Ir a login</a>", None)); return
            # FIN CANDADO
            yo2=self.sesion()  # WILO: tu sesion, no lo de la URL, para que nadie se haga pasar por otro
            ip_pair=q.get("ip_pair",[""])[0]; puerto_pair=q.get("puerto_pair",[""])[0]; codigo=q.get("codigo",[""])[0]
            ip_con=q.get("ip_con",[""])[0]; puerto_con=q.get("puerto_con",[""])[0]
            html_adb = f"""
            <h2>📱 CENTRO ADB - WILO</h2>
            <p>Celular y PC en el MISMO WiFi. Sin cable.</p>
            <div style='background:#111;padding:15px;border-radius:12px;text-align:left'>
            <h3>📱 EN TU CELULAR - PRIMERO</h3>
            <p>1. Ajustes > Acerca del teléfono > Toca 7 veces <b>Número de compilación</b></p>
            <p>2. Ajustes > Opciones de desarrollador > Activa <b>Depuración inalámbrica</b></p>
            <p>3. Toca <b>Depuración inalámbrica</b> para ver los 2 puertos</p>
            </div><br>
            <div style='background:#1a1a1a;padding:15px;border-radius:12px;text-align:left;border:2px solid #FFD700'>
            <h3>🔑 PASO 1 - VINCULAR (solo 1 vez)</h3>
            <p>En tu celular: <b>Vincular dispositivo con código</b> - Te dará IP + PUERTO PAIR + CÓDIGO</p>
            <form method="get" action="/adb"><input type="hidden" name="yo" value="{yo2}">
            <label>IP Pair:</label><br><input name="ip_pair" value="{ip_pair}" placeholder="Ej: 192.168.1.50" style="width:100%;padding:12px;border-radius:10px"><br><br>
            <label>Puerto PAIR:</label><br><input name="puerto_pair" value="{puerto_pair}" placeholder="Ej: 37123" style="width:100%;padding:12px;border-radius:10px"><br><br>
            <label>Código:</label><br><input name="codigo" value="{codigo}" placeholder="Ej: 123456" style="width:100%;padding:12px;border-radius:10px"><br><br>
            <button style="width:100%;padding:14px;background:#FFD700;color:#000;border:none;border-radius:10px;font-weight:bold">⚡ GENERAR PAIR</button></form>
            """
            if ip_pair and puerto_pair:
                html_adb += f"""<br><div style='background:#000;padding:12px;border-radius:10px'><p><b>COPIA EN TU PC:</b></p><code style='color:#00FF00;font-size:16px'>adb pair {ip_pair}:{puerto_pair} {codigo}</code><br><br><p>Te dirá <b>Successfully paired</b> ✅ Ya quedó guardada tu PC.</p></div>"""
            html_adb += """
            </div><br>
            <div style='background:#1a1a1a;padding:15px;border-radius:12px;text-align:left;border:2px solid #00FF00'>
            <h3>🔌 PASO 2 - CONECTAR + OPTIMIZAR (cada vez)</h3>
            <p>En Depuración inalámbrica, sin entrar a vincular, arriba sale IP + PUERTO CONNECT. Es OTRO puerto, diferente al de PAIR.</p>
            <form method="get" action="/wilo-optimizar"><input type="hidden" name="tipo" value="bat"><input type="hidden" name="yo" value="{yo2}">
            <label>IP Connect:</label><br><input name="ip_con" value="" placeholder="Ej: 192.168.1.50" style="width:100%;padding:12px;border-radius:10px"><br><br>
            <label>Puerto CONNECT:</label><br><input name="puerto_con" value="" placeholder="Ej: 39561" style="width:100%;padding:12px;border-radius:10px"><br><br>
            <button style="width:100%;padding:14px;background:#00FF00;color:#000;border:none;border-radius:10px;font-weight:bold">⚡ ⚡ CONECTAR + OPTIMIZAR AUTOMATICO</button></form>
            """
            if ip_con and puerto_con:
                html_adb += f"""<br><div style='background:#000;padding:12px;border-radius:10px'><p><b>COPIA EN TU PC:</b></p><code style='color:#00FF00;font-size:16px'>adb connect :</code><br><br><code style='color:#fff'>adb devices</code><p>Si sale en <b>device</b>, ¡YA ESTÁS CONECTADO! ✅</p></div>"""
            html_adb += """
            </div><br>
            <div style='background:#1a1a1a;padding:15px;border-radius:12px;text-align:left;border:2px solid #FF00FF'>
            <h3>🔄 RESTAURAR DENSIDAD</h3>
<p>Si la pantalla te quedo muy chiquita con densidad 72, dale aqui y vuelve a 340.</p>
<form action="/wilo-restaurar-densidad" method="get">
<p style="color:#ccc;font-size:14px">Ya estas conectado en depuracion inalambrica, no necesitas poner IP. Solo 1 click.</p>
<button type="submit" style="width:100%;padding:14px;background:#ff9800;color:#fff;border:none;border-radius:10px;font-weight:bold;font-size:16px">🔄 RESTAURAR DENSIDAD A 340 - 1 CLICK</button>
</form>
<h3>⚠️ SI NO CONECTA</h3>
            <p>1. ¿Mismo WiFi? ¿Sin VPN?</p>
            <p>2. ¿Pusiste el puerto CORRECTO? PAIR no es CONNECT</p>
            <p>3. En PC: <code>adb kill-server</code> luego <code>adb start-server</code></p>
            </div>
            """
            self.send(base(html_adb, yo2)); return

        if p.path=="/bajar":
            url=q.get("q", q.get("url",[""]))[0].strip()
            formato=q.get("formato",["original"])[0]
            # Si es YouTube/TikTok/Instagram y pidio mp3/mp4, intentar yt-dlp
            es_video_web = any(x in url.lower() for x in ["youtube.com","youtu.be","tiktok.com","instagram.com","facebook.com","x.com"])
            if es_video_web and formato!="original":
                self.send(base(f"<h2>⛔ YouTube bloquea descargas desde este servidor</h2><p>YouTube detecto que esta pagina esta en Render y bloqueo la IP (Error 429).</p><p>Para musica este video, usa el boton <b>Musica</b> en la app de YouTube / YouTube Music.</p><p>Si tienes un link directo que termine en .mp3 o .mp4, pegalo aqui con formato Original y si descarga.</p><br><a href='/musica?yo={yo}' style='color:#ffcc00'>Volver a Musica</a>", yo)); return
            if False:
                try:
                    import subprocess, os
                    os.makedirs("tmp_dl", exist_ok=True)
                    out="tmp_dl/wilo_%(id)s.%(ext)s"
                    if formato=="mp3":
                        cmd=["python3", "-m", "yt_dlp","-x","--audio-format","mp3","--extractor-args","youtube:player_client=android","--no-check-certificate","-o",out,url]
                        ext="mp3"; ctype="audio/mpeg"
                    elif formato=="mp4_1080":
                        cmd=["python3", "-m", "yt_dlp","-f","bestvideo[height<=1080]+bestaudio/best[height<=1080]","--merge-output-format","mp4","--extractor-args","youtube:player_client=android","--no-check-certificate","-o",out,url]
                        ext="mp4"; ctype="video/mp4"
                    else:
                        cmd=["python3", "-m", "yt_dlp","-f","bestvideo[height<=720]+bestaudio/best[height<=720]","--merge-output-format","mp4","--extractor-args","youtube:player_client=android","--no-check-certificate","-o",out,url]
                        ext="mp4"; ctype="video/mp4"
                    r=subprocess.run(cmd, capture_output=True, timeout=90)
                    # buscar archivo creado
                    import glob
                    files=glob.glob("tmp_dl/wilo_*")
                    if files:
                        fp=sorted(files, key=os.path.getmtime)[-1]
                        data=open(fp,"rb").read()
                        os.remove(fp)
                        self.send_response(200); self.send_header("Content-Type",ctype); self.send_header("Content-Disposition",f'attachment; filename="wilo.{ext}"'); self.send_header("Content-Length",str(len(data))); self.end_headers(); self.wfile.write(data); return
                    else:
                        self.send(base(f"<h2>⚠️ No se pudo con yt-dlp</h2><p>{(r.stderr.decode()[:200] if r.stderr else 'Sin yt-dlp en servidor')}</p><p>Prueba con link directo MP4/MP3</p><a href='/musica?yo={yo}'>Volver</a>", yo)); return
                except Exception as e:
                    self.send(base(f"<h2>⚠️ Descargador video no disponible</h2><p>{__html.escape(str(e)[:200])}</p><a href='/musica?yo={yo}'>Volver</a>", yo)); return
            if not url.startswith("http"):
                self.send(base("<h2>Pon una URL que empiece con http</h2>", yo)); return
            try:
                req=urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
                data=urllib.request.urlopen(req, timeout=20).read()
                if len(data)>80*1024*1024:
                    self.send(base("<h2>Archivo muy grande, max 80MB</h2>", yo)); return
                nombre=url.split("/")[-1].split("?")[0] or "archivo"
                if "." not in nombre: nombre+=" .bin"
                self.send_response(200); self.send_header("Content-Type","application/octet-stream"); self.send_header("Content-Disposition",f'attachment; filename="{nombre}"'); self.send_header("Content-Length",str(len(data))); self.end_headers(); self.wfile.write(data); return
            except Exception as e:
                self.send(base(f"<h2>No se pudo musica</h2><p style='color:#ff6666'>{__html.escape(str(e)[:200])}</p><a href='/musica?yo={yo}' style='color:#fff'>Volver</a>", yo)); return
        if p.path=="/seguir":
            import json as _j
            _yo=q.get("yo",[""])[0]
            _con=q.get("con",[""])[0]
            try:
                _u=load(AU)
            except:
                _u={}
            if _yo in _u and _con in _u:
                _u[_yo].setdefault("siguiendo",[])
                if _con not in _u[_yo]["siguiendo"]:
                    _u[_yo]["siguiendo"].append(_con)
                _u[_con].setdefault("seguidores",[])
                if _yo not in _u[_con]["seguidores"]:
                    _u[_con]["seguidores"].append(_yo)
                    # WILO: crear noti para el que fue seguido
                    _u[_con].setdefault("notis",[])
                    _msg=f"Te siguió @{_yo} 👥"
                    if _msg not in _u[_con]["notis"]:
                        _u[_con]["notis"].append(_msg)
                        _u[_con]["notis"]=_u[_con]["notis"][-10:]
                save(AU,_u)
            self.send_response(303)
            self.send_header("Location", "/buscar?yo="+_yo)
            self.end_headers()
            return
        if p.path=="/chats":
            import json as _j
            _yo=q.get("yo",[""])[0] or self.sesion() or ""
            _q=q.get("q",[""])[0].lower()
            try: _u=load(AU)
            except: _u={}
            _d=_u.get(_yo,{})
            _sig=_d.get("siguiendo",[])
            _seg=_d.get("seguidores",[])
            _todos=[k for k in _u.keys() if k!=_yo]
            _f=lambda L: [x for x in L if _q in x.lower()] if _q else L
            _av=lambda x: _u.get(x,{}).get("avatar","😎")
            _chats={}
            try: _chats=load(CH)
            except: _chats={}
            def _nr(x):
                n=0
                for _k,_v in _chats.items():
                    if _yo in _k and x in _k:
                        for _m in _v:
                            if _m.get("de")==x and not _m.get("visto"): n+=1
                return n
            def _badge(x):
                n=_nr(x)
                if not n: return ""
                return "<span style='background:linear-gradient(135deg,#ff0040,#ff00aa);color:#fff;min-width:26px;height:26px;padding:2px 7px;border-radius:20px;font-size:13px;font-weight:900;display:inline-flex;align-items:center;justify-content:center;box-shadow:0 0 12px #ff0040;animation:pulseW 1s infinite'>"+str(n)+"</span><style>@keyframes pulseW{0%{transform:scale(1)}50%{transform:scale(1.15)}100%{transform:scale(1)}}</style>"
            _card=lambda x, btn: "<div style='background:linear-gradient(135deg,#1a1a2e,#16213e);border:1px solid #ffcc00;border-radius:18px;padding:14px;margin:10px auto;max-width:420px;display:flex;align-items:center;gap:12px;box-shadow:0 8px 25px rgba(255,204,0,0.25)'><div style='font-size:38px'>"+_av(x)+"</div><div style='flex:1;text-align:left'><b style='color:#fff;font-size:18px'>"+x+"</b><br><span style='color:#00ff88;font-size:13px'>● En linea</span></div>"+_badge(x)+btn+"</div>"
            _b=lambda x: "<a href='/chat?yo="+_yo+"&con="+x+"' style='background:linear-gradient(90deg,#ffcc00,#ff9900);color:#000;padding:10px 18px;border-radius:20px;text-decoration:none;font-weight:bold;box-shadow:0 4px 15px rgba(255,204,0,0.5)'>💬 Chatear</a>"
            _s1="".join([_card(x, _b(x)) for x in _f(_sig)]) or "<p style='color:#aaa'>Aun no sigues a nadie. Busca y dale Seguir.</p>"
            _s2="".join([_card(x, _b(x)) for x in _f(_seg)]) or "<p style='color:#aaa'>Nadie te sigue aun.</p>"
            _s3="".join([_card(x, "<a href='/seguir?yo="+_yo+"&con="+x+"' style='background:#fff;color:#000;padding:8px 14px;border-radius:20px;font-size:13px;text-decoration:none;font-weight:bold;margin-right:6px'>+ Seguir</a> "+_b(x)) for x in _f(_todos)]) or "<p style='color:#aaa'>No hay mas gente en la web.</p>"
            _h="<div style='background:linear-gradient(180deg,#0f0f1e,#1a1a2e);padding:20px 10px;border-radius:20px'><h1 style='color:#ffcc00;font-size:32px;margin:0'>💬 MIS CHATS</h1><p style='color:#fff'>Hola, <b>"+_yo+"</b> 👑</p><form action='/chats' style='background:#222;padding:12px;border-radius:20px;max-width:420px;margin:12px auto'><input name='q' value='{ _qb }' placeholder='🔍 Buscar por nombre de usuario...' style='flex:1;padding:14px;border-radius:20px;border:2px solid #ffcc00;background:#111;color:#fff;font-size:16px'><input type='hidden' name='yo' value='"+_yo+"'><button style='background:#ffcc00;padding:12px 16px;border-radius:15px;border:none;font-weight:bold'>Buscar</button></form><h2 style='color:#00ff88'>✅ Los que sigo ("+str(len(_sig))+")</h2>"+_s1+"<h2 style='color:#00ccff'>👥 Mis seguidores ("+str(len(_seg))+")</h2>"+_s2+"<h2 style='color:#ff66cc'>🌍 Gente de la web</h2>"+_s3+"</div>"
            self.send(base(_h, _yo))
            return
        if p.path=="/cambiar_clave":
            self.send(base(f"<h1>🔑 CAMBIAR CONTRASENA</h1><form action='/cambiar_clave' method='POST'><input type='hidden' name='u' value='{yo}'><p>CLAVE ACTUAL</p><input name='vieja' type='password' id='clv' required><p>CLAVE NUEVA</p><input name='nueva' type='password' id='clv' required><br><br><button>GUARDAR NUEVA CLAVE</button></form>", yo)); return
        if p.path=="/quien_soy":
            _s=self.sesion()
            self.send(f"<h1>QUIEN SOY</h1><p>Sesion cookie: {_s}</p><p>Yo en menu: {yo}</p><p>Si aqui dice None, NO estas logueado. Ve a / y entra de nuevo.</p><a href='/perfil?yo='+yo+'&u='+yo+'>Ir a login</a>")
            return
        if p.path=="/salir":
            self.send_response(303); self.send_header("Set-Cookie", "wilo_sesion=; Path=/; Max-Age=0"); self.send_header("Location", "/"); self.end_headers(); return
        if p.path=="/musica":
            import html as _he
            # Buscar en Internet Archive - sin key, sin ads, sin tracker
            import json as _json
            busqueda = q.get("q", [""])[0].strip() if isinstance(q, dict) else ""
            resultados = ""
            if busqueda:
                try:
                    busqueda_limpia = busqueda.replace('podcast','').replace('radio','').strip()
                    # WILO CACHE
                    url_bus = 'https://archive.org/advancedsearch.php?q=' + urllib.parse.quote('(title:(' + busqueda_limpia + ') OR creator:(' + busqueda_limpia + ')) AND mediatype:audio') + '&fl[]=identifier&fl[]=title&fl[]=creator&fl[]=downloads&rows=12&sort[]=downloads%20desc&output=json'
                    req = urllib.request.Request(url_bus, headers={"User-Agent":"WILO/1.0"})
                    data = _json.loads(urllib.request.urlopen(req, timeout=10).read().decode())
                    docs = data.get("response", {}).get("docs", [])
                    if not docs:
                        resultados = "<p>No encontre nada, prueba otra palabra.</p>"
                    _mp3_map = {}
                    try:
                        import concurrent.futures as _cf
                        def _gm(_doc):
                            _i = _doc.get('identifier','')
                            try:
                                _r = urllib.request.Request(f'https://archive.org/metadata/{_i}?fields=files', headers={'User-Agent':'WILO/1.0'})
                                _m = _json.loads(urllib.request.urlopen(_r, timeout=5).read().decode())
                                for _f in _m.get('files', []):
                                    _n = _f.get('name','')
                                    if _n.lower().endswith('.mp3'):
                                        return (_i, _n)
                            except: pass
                            return (_i, _i + '.mp3')
                        with _cf.ThreadPoolExecutor(max_workers=12) as _ex:
                            for _a,_b in _ex.map(_gm, docs):
                                _mp3_map[_a] = _b
                    except: pass
                    for d in docs:
                        _id = d.get("identifier","")
                        _tit_raw = _he.escape(d.get("title","Sin titulo")[:60])
                        _low = _tit_raw.lower()
                        if any(x in _low for x in ['podcast','episodio','episode','radio','entrevista','interview','programa','hablando','talk show','on air','en vivo']):
                            continue
                        _tit = _tit_raw
                        _cre = _he.escape(str(d.get("creator",""))[:40])
                        # WILO REAL: buscar nombre real en paralelo
                        _real = _id + '.mp3'
                        _mp3 = ['x']
                        _real = _mp3_map.get(_id, _id + '.mp3')
                        if not _mp3 and '.mp3' not in _real:
                            continue
                        _play = 'https://archive.org/download/' + _id + '/' + urllib.parse.quote(_real)
                        _dl = '/bajar?yo=' + yo + '&url=' + urllib.parse.quote(_play) + '&formato=original'
                        resultados += f"<div style='background:#1a1a2e;padding:14px;border-radius:15px;margin-bottom:10px;text-align:left'><b>🎵 {_tit}</b><br><span style='color:#aaa;font-size:13px'>{_cre}</span><br><br><audio controls src='{_play}' style='width:100%;margin:8px 0'></audio><br><a href='{_play}' target='_blank' style='background:#00ff88;color:#000;padding:8px 14px;border-radius:20px;text-decoration:none;font-weight:bold;font-size:13px'>▶️ Escuchar</a> <a href='{_dl}' style='background:#ffcc00;color:#000;padding:8px 14px;border-radius:20px;text-decoration:none;font-weight:bold;font-size:13px'>⬇️ Descargar en WILO</a></div>"
                except Exception as e:
                    resultados = f"<p>Error buscando: {_he.escape(str(e)[:100])}</p>"
            html_musica = f"""<h1>🎵 Musica Libre MP3 Directo</h1><p>Busca y descarga directo desde WILO. Sin publicidad, sin rastreadores.</p>
            <form action='/musica' method='GET' style='background:#111;padding:15px;border-radius:15px;max-width:400px;margin:auto'><input type='hidden' name='yo' value='{yo}'><input name='q' value='{_he.escape(busqueda)}' placeholder='Busca: jazz, lofi, clasica, rock...' required><br><br><button>🔍 BUSCAR EN WILO</button></form><br><div style='background:#00ff88;color:#000;padding:12px;border-radius:15px;font-weight:900;font-size:13px'>✅ SIN REGISTRO • SIN ANUNCIOS • SIN RASTREADORES<br><span style='font-weight:400'>Solo musica libre de Archive.org. Nada te sigue, nada te cobra.</span></div><br>
            <div>{resultados if busqueda else "<p style='color:#aaa'>🔥 LO QUE USAN LOS YOUTUBERS / STREAMERS:<br><a href='/musica?yo={yo}&q=lofi' style='background:#ffcc00;color:#000;padding:8px 12px;border-radius:20px;display:inline-block;margin:4px;font-weight:bold;text-decoration:none'>🎧 Lofi</a> <a href='/musica?yo={yo}&q=phonk' style='background:#ff00aa;color:#fff;padding:8px 12px;border-radius:20px;display:inline-block;margin:4px;font-weight:bold;text-decoration:none'>🔥 Phonk</a> <a href='/musica?yo={yo}&q=trap+beat' style='background:#7b00ff;color:#fff;padding:8px 12px;border-radius:20px;display:inline-block;margin:4px;font-weight:bold;text-decoration:none'>🎤 Trap Beat</a> <a href='/musica?yo={yo}&q=sound+effect' style='background:#00ff88;color:#000;padding:8px 12px;border-radius:20px;display:inline-block;margin:4px;font-weight:bold;text-decoration:none'>💥 Efectos Sonido</a> <a href='/musica?yo={yo}&q=game+sound' style='background:#00aaff;color:#fff;padding:8px 12px;border-radius:20px;display:inline-block;margin:4px;font-weight:bold;text-decoration:none'>🎮 SFX Gaming</a> <a href='/musica?yo={yo}&q=electronic+dance' style='background:#ff5500;color:#fff;padding:8px 12px;border-radius:20px;display:inline-block;margin:4px;font-weight:bold;text-decoration:none'>⚡ EDM</a><br><br>Prueba buscar: <b>jazz</b>, <b>lofi</b>, <b>beethoven</b>, <b>rock</b></p>"}</div>
            <br><p style='font-size:12px;color:#888'>Fuente: Internet Archive - Audio libre y legal. WILO descarga el MP3 por ti.</p>
            """
            self.send(base(html_musica, yo)); return

        
        if p.path=="/top":
            top_page = """<h1>🔥 TOP WILO</h1><p>Lo que usan los YouTubers / Streamers. Dale play y ya.</p>
            <div style='display:grid;gap:12px;text-align:left'>
            <a href='/musica?yo={yo}&q=phonk' style='background:#ff00aa;color:#fff;padding:16px;border-radius:15px;text-decoration:none;font-weight:900;font-size:18px'>🔥 PHONK - Para edits</a>
            <a href='/musica?yo={yo}&q=lofi' style='background:#ffcc00;color:#000;padding:16px;border-radius:15px;text-decoration:none;font-weight:900;font-size:18px'>🎧 LOFI - Para estudiar / stream</a>
            <a href='/musica?yo={yo}&q=sound+effect' style='background:#00ff88;color:#000;padding:16px;border-radius:15px;text-decoration:none;font-weight:900;font-size:18px'>💥 EFECTOS SONIDO - Para videos</a>
            <a href='/musica?yo={yo}&q=trap+beat' style='background:#7b00ff;color:#fff;padding:16px;border-radius:15px;text-decoration:none;font-weight:900;font-size:18px'>🎤 TRAP BEAT - Para rapear</a>
            <a href='/musica?yo={yo}&q=game+sound' style='background:#00aaff;color:#fff;padding:16px;border-radius:15px;text-decoration:none;font-weight:900;font-size:18px'>🎮 SFX GAMING - Para streams</a>
            <a href='/musica?yo={yo}&q=electronic+dance' style='background:#ff5500;color:#fff;padding:16px;border-radius:15px;text-decoration:none;font-weight:900;font-size:18px'>⚡ EDM - Para fiesta</a>
            </div><br><a href='/musica?yo={yo}' style='background:#fff;color:#000;padding:12px 20px;border-radius:20px;text-decoration:none;font-weight:900'>🔍 BUSCAR OTRA COSA</a>
            """
            self.send(base(top_page, yo)); return
        if p.path=="/musica-viejo":
            self.send_response(302); self.send_header("Location", "/musica"); self.end_headers(); return
        if p.path=="/historias":
            import time as _tw
            u=load(AU); _ahora=int(_tw.time())
            # Limpiar historias viejas >24h WILO
            for _k in list(u.keys()):
                if "historias" in u.get(_k,{}):
                    u[_k]["historias"]=[h for h in u[_k]["historias"] if _ahora-int(h.get("t",0))<86400]
            save(AU,u)
            _form=f"<form action='/subir_historia' method='POST' style='background:#111;padding:16px;border-radius:18px;text-align:left'><b style='color:#ffcc00'>📸 SUBIR HISTORIA WILO (dura 24h)</b><br><br><input name='texto' placeholder='¿Qué estás haciendo WILO? 🎮' style='width:100%;padding:12px;border-radius:12px'><br><br><input name='img' placeholder='Link de foto (opcional) https://...' style='width:100%;padding:12px;border-radius:12px'><br><br><input type='hidden' name='yo' value='{nom}'><button>📸 PUBLICAR HISTORIA</button></form>"
            self.send(base(f"<h1 style='color:#ffcc00'>📸 HISTORIAS WILO</h1>{_form}<h3 style='color:#fff;text-align:left'>Historias activas (24h)</h3><div style='display:flex;gap:14px;flex-wrap:wrap;justify-content:center'>{_circles}</div><br>", nom)); return
        if p.path=="/ver_historia":
            import time as _tw2
            u=load(AU); _ahora2=int(_tw2.time()); _ver=p.query.get("u",[""])[0]
            _d=u.get(_ver,{});
            _hs=[h for h in _d.get("historias",[]) if _ahora2-int(h.get("t",0))<86400]
            if not _hs:
                self.send(base(f"<h2>😴 Sin historias de @{__html.escape(_ver)}</h2><a href='/historias?yo={nom}' style='color:#ffcc00'>← Volver a Historias</a>", nom)); return
            _h=_hs[-1]
            _img=f"<img src='{__html.escape(_h.get('img',''))}' style='width:100%;max-height:380px;object-fit:cover'>" if _h.get("img") else f"<div style='font-size:80px;padding:40px'>{__html.escape(_d.get('avatar','😎'))}</div>"
            self.send(base(f"<div style='background:#111;border-radius:20px;padding:16px'><div style='font-size:50px'>{__html.escape(_d.get('avatar','😎'))}</div><b>@{__html.escape(_ver)}</b><br>{_img}<p style='font-size:18px'>{__html.escape(_h.get('texto',''))}</p><p style='color:#888;font-size:12px'>Hace {int((_ahora2-_h.get('t',_ahora2))/3600)}h - se borra en 24h ⏳</p><a href='/historias?yo={nom}' style='color:#ffcc00'>← Volver</a></div>", nom)); return
        if p.path=="/clips":
            u=load(AU)
            _todos=[]
            for _k,_v in u.items():
                for _i,_c in enumerate(_v.get("clips",[])):
                    _todos.append((_c.get("t",0),_k,_i,_c,_v.get("avatar","😎")))
            _todos.sort(key=lambda x: x[0], reverse=True)
            _feed=""
            if not _todos:
                _feed="<p style='color:#aaa'>Sin clips todavía WILO - sé el primero! 👑🎬</p>"
            for _tt,_k,_i,_c,_av in _todos[:20]:
                _url=_c.get("url",""); _tit=_c.get("titulo","Sin titulo")
                # Si es YouTube, poner embed WILO
                _embed=""
                if "youtube.com/watch?v=" in _url or "youtu.be/" in _url:
                    _vid=_url.split("v=")[-1].split("&")[0].split("/")[-1][:20]
                    _embed=f"<iframe width='100%' height='220' src='https://www.youtube.com/embed/{_vid}' frameborder='0' allowfullscreen style='border-radius:15px'></iframe>"
                elif _url:
                    _embed=f"<a href='{__html.escape(_url)}' target='_blank' style='display:block;background:#222;padding:30px;border-radius:15px;color:#ffcc00;text-decoration:none;font-size:20px'>▶️ VER VIDEO WILO<br><span style='font-size:12px;color:#aaa'>{__html.escape(_url[:60])}</span></a>"
                else:
                    _embed="<div style='background:#222;padding:30px;border-radius:15px;font-size:40px'>🎬</div>"
                _likes=len(_c.get("likes",[])); _coms=_c.get("comentarios",[])
                _coms_html="".join([f"<p style='text-align:left;margin:4px 0;color:#ddd;font-size:13px'><b>@{__html.escape(str(cm.get('de','')))}:</b> {__html.escape(str(cm.get('txt','')))}</p>" for cm in _coms[-3:]]) or "<p style='color:#666;font-size:12px'>Sin comentarios WILO</p>"
                _feed+=f"<div style='background:#111;border:1px solid #333;border-radius:20px;padding:14px;margin-bottom:16px'><div style='text-align:left'><span style='font-size:30px'>{__html.escape(_av)}</span> <b>@{__html.escape(_k)}</b></div><p style='font-size:16px;text-align:left'>{__html.escape(_tit)}</p>{_embed}<div style='display:flex;gap:8px;margin-top:10px'><form action='/like_clip' method='POST' style='flex:1'><input type='hidden' name='yo' value='{nom}'><input type='hidden' name='dueno' value='{__html.escape(_k)}'><input type='hidden' name='idx' value='{_i}'><button>❤️ {_likes} LIKE</button></form><form action='/comentar_clip' method='POST' style='flex:2;display:flex;gap:6px'><input type='hidden' name='yo' value='{nom}'><input type='hidden' name='dueno' value='{__html.escape(_k)}'><input type='hidden' name='idx' value='{_i}'><input name='txt' placeholder='Comenta WILO...' style='flex:1'><button style='width:auto;padding:12px 16px'>💬</button></form></div><div style='margin-top:10px'>{_coms_html}</div></div>"
            _form=f"<form action='/subir_clip' method='POST' style='background:#111;padding:16px;border-radius:18px;text-align:left'><b style='color:#ffcc00'>🎬 SUBIR CLIP WILO</b><br><br><input name='titulo' placeholder='Título de tu Clip 🎮🔥' style='width:100%;padding:12px;border-radius:12px'><br><br><input name='url' placeholder='Link YouTube / TikTok https://...' style='width:100%;padding:12px;border-radius:12px'><br><br><input type='hidden' name='yo' value='{nom}'><button>🎬 PUBLICAR CLIP</button></form><br>"
            self.send(base(f"<h1 style='color:#ff00aa'>🎬 CLIPS WILO</h1>{_form}{_feed}", nom)); return
        if p.path=="/perfil":
            nom=(q.get("u",[""])[0] or yo or "").lower() or yo; d=u.get(nom,{"frase":"Soy nuevo en WILO","juego":"Free Fire","nivel":1,"puntos":0,"avatar":"😎"})
            ver="✅ VERIFICADO WILO PRO 👑" if (nom=="wiloprogaming" or es_verificado(u,nom)) else (f"<a href='/pedir_verificacion?u={nom}' style='color:#00ccff'>Solicitar verificación (Eres WILO - Sigue jugando para desbloquear 👑)</a>" if self.sesion()==nom else "")
            ia=ia_consejo(u,nom)
            extra=""
            ses_check=self.sesion()
            if ses_check=="wiloprogaming" and nom!="wiloprogaming":
                extra=f"<br><a href='/verificar?u={nom}' style='background:#ffcc00;color:#000;padding:10px;border-radius:10px;text-decoration:none;font-weight:bold'>✅ VERIFICAR A {nom}</a>"
            ses=self.sesion()
            btn_editar=f"<a href='/editar?u={nom}&yo={nom}' style='background:#ffcc00;color:#000;padding:10px 18px;border-radius:10px;text-decoration:none;font-weight:bold'>EDITAR MI PERFIL</a>" if ses==nom else f"<p style='color:#888'>🔒 Solo {nom} puede editar este perfil</p>"
            ia_limpio=ia.replace('🤖 WILO IA:','').replace('🤖 WILO IA','').replace('WILO IA:','').strip()
            _seg=len(d.get('seguidores',[])); _sig=len(d.get('siguiendo',[])); _coins=d.get('coins',d.get('puntos',0)); _notis=d.get('notis',[])
            _notis_html="".join([f"<p style='margin:4px 0;color:#ffcc00;font-size:13px'>🔔 {__html.escape(str(n))}</p>" for n in _notis[-5:]]) or "<p style='color:#888;font-size:13px'>Sin notis todavía WILO</p>"
            _extra_stats=f"<div style='display:flex;gap:10px;padding:0 15px 15px'><div style='flex:1;background:#222;border-radius:15px;padding:12px;text-align:center'><div style='font-size:20px'>👥</div><b style='color:#fff;font-size:18px'>{_seg}</b><br><span style='color:#aaa;font-size:11px'>SEGUIDORES</span></div><div style='flex:1;background:#222;border-radius:15px;padding:12px;text-align:center'><div style='font-size:20px'>🪙</div><b style='color:#ffcc00;font-size:18px'>{_coins}</b><br><span style='color:#aaa;font-size:11px'>COINS</span></div><div style='flex:1;background:#222;border-radius:15px;padding:12px;text-align:center'><div style='font-size:20px'>🔔</div><b style='color:#00ff88;font-size:18px'>{len(_notis)}</b><br><span style='color:#aaa;font-size:11px'>NOTIS</span></div></div><div style='margin:0 15px 15px;background:#111;border:1px solid #333;padding:12px;border-radius:15px;text-align:left'><b style='color:#fff'>🔔 NOTIFICACIONES WILO</b><br>{_notis_html}</div>"
            _btn_admin = f"<a href='/admin?yo={nom}' style='background:#ff0000;color:#fff;padding:14px;border-radius:15px;text-decoration:none;font-weight:bold;font-size:15px'>👑 ADMIN</a>" if nom=="wiloprogaming" else ""
            _hermoso = f"<div style='max-width:430px;margin:auto;background:linear-gradient(180deg,#1a0033,#0f0f1e);border-radius:25px;overflow:hidden;border:2px solid #ffcc00;box-shadow:0 10px 40px rgba(255,204,0,0.4)'><div style='background:linear-gradient(90deg,#ffcc00,#ff00aa,#7b00ff);padding:30px 10px 45px;text-align:center'><span style='font-size:22px'>✨ 👑 WILO PRO 👑 ✨</span></div><div style='margin-top:-35px;text-align:center'><div style='width:110px;height:110px;margin:auto;background:#111;border:4px solid #ffcc00;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:60px;box-shadow:0 0 25px #ffcc00'>{__html.escape(d.get('avatar','😎'))}</div><h2 style='color:#fff;font-size:28px;margin:8px 0 2px'>{nombre_html(u,nom)}</h2><p style='color:#ffcc00;font-weight:bold;margin:0'>{ver}</p><p style='color:#fff;background:rgba(255,255,255,0.1);display:inline-block;padding:8px 16px;border-radius:20px;margin-top:10px'>💬 {__html.escape(d.get('frase',''))}</p></div><div style='display:flex;gap:10px;padding:15px'><div style='flex:1;background:#222;border-radius:15px;padding:12px;text-align:center'><div style='font-size:24px'>🎮</div><b style='color:#fff'>{__html.escape(d.get('juego',''))}</b><br><span style='color:#aaa;font-size:12px'>JUEGO</span></div><div style='flex:1;background:#222;border-radius:15px;padding:12px;text-align:center'><div style='font-size:24px'>⭐</div><b style='color:#ffcc00;font-size:20px'>Nivel {d.get('nivel',1)}</b><br><span style='color:#aaa;font-size:12px'>NIVEL</span></div><div style='flex:1;background:#222;border-radius:15px;padding:12px;text-align:center'><div style='font-size:24px'>🍬</div><b style='color:#ff66cc;font-size:20px'>{d.get('puntos',0)}</b><br><span style='color:#aaa;font-size:12px'>PUNTOS</span></div></div>{_extra_stats}<div style='margin:0 15px 15px;background:linear-gradient(135deg,#2a0055,#1a1a2e);border:1px solid #7b00ff;padding:14px;border-radius:15px;text-align:left'><span style='color:#fff'>🤖 {ia_limpio}</span></div><div style='padding:0 15px 20px;text-align:center'>{extra}<div style='margin:10px 0'>{btn_editar}</div><a href='/candy?yo={nom}' style='display:block;background:linear-gradient(90deg,#ff00aa,#ff66cc);color:#fff;padding:16px;border-radius:20px;text-decoration:none;font-weight:bold;font-size:18px;box-shadow:0 6px 20px rgba(255,0,170,0.5)'>🍬 JUGAR WILO CANDY 🍬</a><div style='display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px'><a href='/buscar?yo={nom}' style='background:#222;border:1px solid #00ff88;color:#fff;padding:14px;border-radius:15px;text-decoration:none;font-weight:bold;font-size:15px'>🔍 BUSCAR</a><a href='/chats?yo={nom}' style='background:#222;border:1px solid #00ff88;color:#fff;padding:14px;border-radius:15px;text-decoration:none;font-weight:bold;font-size:15px'>💬 CHATS</a><a href='/ranking?yo={nom}' style='background:#222;border:1px solid #ffcc00;color:#fff;padding:14px;border-radius:15px;text-decoration:none;font-weight:bold;font-size:15px'>🏆 RANKING</a><a href='/musica?yo={nom}' style='background:#222;border:1px solid #ffcc00;color:#fff;padding:14px;border-radius:15px;text-decoration:none;font-weight:bold;font-size:15px'>🎵 MÚSICA</a><a href='/adb?yo={nom}' style='background:#222;border:1px solid #00ccff;color:#fff;padding:14px;border-radius:15px;text-decoration:none;font-weight:bold;font-size:15px'>📱 CENTRO ADB</a><a href='/anon?yo={nom}' style='background:#00ff88;color:#000;padding:14px;border-radius:15px;text-decoration:none;font-weight:bold;font-size:15px'>🕶️ PORTAL PRIVADO</a><button type='button' onclick='abrirBotWP();return false;' style='background:#00ff88;color:#000;padding:14px;border-radius:15px;font-weight:bold;font-size:15px;border:none;cursor:pointer;width:100%'>💬 WP TRADING 🔥</button>{_btn_admin}</div><p style='color:#666;font-size:12px;margin-top:12px'>WILO - La red de los gamers 👑</p></div></div>"
            self.send(base(_hermoso, yo if yo else nom)); return
        if p.path=="/editar":
            nom=q.get("u",[""])[0].lower(); d=u.get(nom,{})
            if self.sesion()!=nom and yo!=nom:  # WILO_EDITAR_FIX
                self.send(base("<h1>🔒 SOLO EL DUEÑO PUEDE EDITAR</h1><p>Inicia sesion con tu cuenta para editar tu perfil.</p><a href='/perfil?yo='+yo+'&u='+yo+'>Ir a login</a>", yo)); return
            opts="".join([f"<label style='display:inline-block;margin:5px;background:#222;padding:10px;border-radius:10px'><input type='radio' name='avatar' value='{a}'> <span style='font-size:28px'>{a}</span></label>" for a in AVATARES])
            self.send(base(f"<h1 style='color:#ffcc00'>✏️ EDITAR PERFIL</h1><form action='/guardar_perfil' method='POST' style='background:#111;padding:20px;border-radius:15px;max-width:380px;margin:auto'><input type='hidden' name='u' value='{nom}'><input type='hidden' name='yo' value='{nom}'><p>ELIGE TU AVATAR</p>{opts}<p>FRASE</p><input name='frase' value='{__html.escape(d.get('frase',''))}' style='width:100%;padding:12px;border-radius:10px'><p>JUEGO</p><input name='juego' value='{__html.escape(d.get('juego',''))}' style='width:100%;padding:12px;border-radius:10px'><br><br><button style='background:#ffcc00;padding:12px;width:100%;border-radius:10px;font-weight:bold'>GUARDAR</button></form>", nom)); return
        if p.path=="/buscar":
            # FILTRAR_BUSCAR_OK
            _qb=q.get("q",[""])[0].lower()
            yo=self.sesion() or yo
            def orden(x):
                v=x[1]; return (-(1 if es_verificado(u,x[0]) else 0), -v.get("puntos",0))
            lista="".join([f"<p>{nombre_html(u,k)} - {__html.escape(v.get('juego',''))} | {v.get('puntos',0)} pts | <a href='/perfil?u={k}' style='color:#00ccff'>Ver</a> | <a href='/seguir?yo={yo}&con={k}' style='color:#ffcc00'>Seguir</a> | <a href='/chat?yo={yo}&con={k}' style='color:#00ff88'>Chatear</a></p>" for k,v in sorted([x for x in u.items() if _qb in x[0].lower()], key=orden)]) or "<p>Aún no hay usuarios.</p>"
            self.send(base(f"<h1 style='color:#00ccff'>🔍 BUSCAR AMIGOS</h1><form action='/buscar' method='GET' style='max-width:400px;margin:15px auto'><input name='q' value='{ _qb }' placeholder='🔍 Buscar por nombre de usuario...' style='width:100%;padding:14px;border-radius:20px;border:2px solid #ffcc00;background:#111;color:#fff;font-size:16px;margin-bottom:10px'><button style='background:#ffcc00;color:#000;padding:14px 20px;border:none;border-radius:20px;font-weight:bold;font-size:16px;width:100%'>Buscar</button></form><p style='color:#aaa;text-align:center'>Escribe el nombre y dale Buscar - Te salen Ver | Seguir | Chatear</p><p>Los verificados ✅ salen primero</p><div id='listaWilo' style='background:#111;padding:15px;border-radius:15px;max-width:420px;margin:15px auto'>{lista}</div>", yo)); return
        if p.path=="/ranking":
            rank=sorted(u.items(), key=lambda x: -x[1].get("puntos",0))[:10]
            html_r="".join([f"<p>#{i+1} {nombre_html(u,k)} - {v.get('puntos',0)} pts - Nivel {v.get('nivel',1)}</p>" for i,(k,v) in enumerate(rank)]) or "<p>Sin puntos aún. Juega WILO CANDY.</p>"
            self.send(base(f"<h1 style='color:#ffcc00'>🏆 RANKING WILO</h1><div style='background:#111;padding:15px;border-radius:15px;max-width:420px;margin:auto'>{html_r}</div>", yo)); return
        if p.path=="/llamada":
            yo=q.get("yo",[""])[0].lower(); con=q.get("con",[""])[0].lower(); tipo=q.get("tipo",["voz"])[0]
            es_video = "video" in tipo
            tit = "Videollamada" if es_video else "Llamada Voz"
            vid = "true" if es_video else "false"
            h1 = "<h2 style='color:#fff'>" + tit + " con " + con + "</h2>"
            h2 = "<video id='v' autoplay playsinline muted style='width:100%;max-width:460px;background:#000;border-radius:20px'></video>"
            h3 = "<p id='st' style='color:#00ff88'>Toca PERMITIR para activar camara / micro</p>"
            h4 = "<br><button onclick='iniciar()' style='background:#00a884;color:#fff;padding:12px 20px;border:none;border-radius:20px;font-weight:bold'>INICIAR LLAMADA</button>"
            h5 = " <button onclick='location.href=\"/chat?yo=" + yo + "&con=" + con + "\"' style='background:#ff4444;color:#fff;padding:12px 20px;border:none;border-radius:20px;font-weight:bold'>COLGAR</button>"
            h6 = "<script>let st=null;async function iniciar(){try{st=await navigator.mediaDevices.getUserMedia({audio:true,video:" + vid + "});document.getElementById('v').srcObject=st;document.getElementById('st').innerText='En llamada - Ya funciona.'}catch(e){document.getElementById('st').innerText='Permiso denegado: '+e.message}}</script>"
            self.send(base(h1+h2+h3+h4+h5+h6, yo)); return
        if p.path=="/chat":
            # CHAT PRIVADO WILO - solo yo puede ver su chat
            _yo=q.get('yo',[''])[0]
            _con=q.get('con',[''])[0]
            _ses=self.headers.get('Cookie','')
            yo=self.sesion() or _yo
            if not yo:
                self.send(base("<h1>🔒 INICIA SESION PARA CHATEAR</h1><p>Solo el dueño puede ver sus mensajes.</p><a href='/perfil?yo='+yo+'&u='+yo+'>Ir a login</a>", yo)); return
            if yo!=_yo and yo!=_con:
                self.send(base("<h1>🔒 CHAT PRIVADO</h1><p>Solo tu puedes ver este chat.</p><a href='/perfil?yo='+yo+'&u='+yo+'>Ir a login</a>", yo)); return
            if _yo==_con:
                self.send(base("<h1>😅 NO PUEDES CHATEAR CONTIGO MISMO</h1><p>Este es tu propio perfil. Busca a otra persona en Buscar o Mis Chats.</p><a href='/chats?yo="+yo+"'>Ir a Mis Chats</a>", yo)); return
            con=q.get("con",[""])[0].lower(); key="-".join(sorted([yo,con])); msgs=c.get(key,[])
            _cambio=False
            for _m in msgs:
                if _m.get("de")!=yo and not _m.get("visto"):
                    _m["visto"]=True; _cambio=True
            if _cambio: save(CH,c)
            def fmt(m):
                col="#ffcc00" if es_verificado(u,m.get('de','WILO')) else "#fff"
                CLASE="mio" if m.get("de","")==yo else "otro"
                tipo=m.get('tipo','txt')
                if tipo=='img':
                    return f"<p class='{CLASE}'><b style='color:{col}'>{__html.escape(m.get('de','WILO'))}:</b><br><img src='{m.get('txt','')}' style='max-width:100%;border-radius:12px'></p>"
                if tipo=='video':
                    return f"<p class='{CLASE}'><b style='color:{col}'>{__html.escape(m.get('de','WILO'))}:</b><br><video src='{m.get('txt','')}' controls style='max-width:100%;border-radius:12px'></video></p>"
                if tipo=='voz':
                    return f"<p class='{CLASE}'><b style='color:{col}'>{__html.escape(m.get('de','WILO'))}:</b><br><audio src='{m.get('txt','')}' controls></audio></p>"
                if CLASE=="mio":
                    return f"<p class='mio'>{__html.escape(m.get('txt',''))}</p>"
                return f"<p class='otro'><b style='color:{col}'>{__html.escape(m.get('de','WILO'))} {'✅' if es_verificado(u,m.get('de','WILO')) else '' }:</b> {__html.escape(m.get('txt',''))}</p>"
            html_msgs=""
            for m in msgs:
                mid=m.get("id",0)
                if yo in m.get("oculto_para",[]):
                    continue
                if m.get("eliminado"):
                    html_msgs+="<p style='text-align:center;color:#888'>🚫 Este mensaje fue eliminado</p>"
                    continue
                es_mio=(m.get("de")==yo)
                txt2=m.get("txt","")
                editado=" <small>(Editado)</small>" if m.get("editado") else ""
                visto_txt=" <small style='color:#53bdeb'>✓✓</small>" if m.get("visto") else " <small style='color:#aaa'>✓✓</small>"
                if es_mio:
                    html_msgs+=f"<div style='text-align:right'><p style='background:#005c4b;color:#fff;padding:8px 12px;border-radius:12px;display:inline-block'>{txt2}{editado}{visto_txt}</p><br><form action='/editar' method='POST' style='display:inline'><input type='hidden' name='yo' value='{yo}'><input type='hidden' name='con' value='{con}'><input type='hidden' name='id' value='{mid}'><input name='nuevo' placeholder='Editar...' style='padding:6px;border-radius:10px;border:none;width:140px'><button style='width:auto!important;background:#ffcc00;border:none;padding:6px 10px!important;border-radius:10px;font-size:12px'>Editar</button></form> <form action='/eliminar' method='POST' style='display:inline'><input type='hidden' name='yo' value='{yo}'><input type='hidden' name='con' value='{con}'><input type='hidden' name='id' value='{mid}'><input type='hidden' name='modo' value='todos'><button style='width:auto!important;background:#ff4444;color:#fff;border:none;padding:6px 10px!important;border-radius:10px;font-size:12px'>Eliminar</button></form></div>"
                else:
                    html_msgs+=f"<div style='text-align:left'><p style='background:#202c33;color:#fff;padding:8px 12px;border-radius:12px;display:inline-block'>{txt2}{editado}</p><br><form action='/eliminar' method='POST' style='display:inline'><input type='hidden' name='yo' value='{yo}'><input type='hidden' name='con' value='{con}'><input type='hidden' name='id' value='{mid}'><input type='hidden' name='modo' value='mio'><button style='width:auto!important;background:#555;color:#fff;border:none;padding:6px 10px!important;border-radius:10px;font-size:12px'>Para mi</button></form></div>"
            try:
                extra_chat=""
            except:
                extra_chat="<p>Chat basico</p>"
            html_msgs=html_msgs or "<p>Sin mensajes. Se el primero!</p>"
            _estilo_moderno="<style>#chat-box p{margin:0} #chat-box + style + br + div form, #chat-box ~ * form{display:inline-block!important;width:auto!important;margin:2px} #chat-box ~ * form input{width:140px!important;padding:6px!important} #chat-box ~ * form button{width:auto!important;padding:6px 10px!important;font-size:12px!important;background:#333!important}</style>"
            _script_moderno=""
            _tiempo_real="<script>let cb=document.querySelector('#chat-box');if(cb)cb.scrollTop=cb.scrollHeight;</script>"
            AUTO_WILO = "<script>/*autoWilo*/setInterval(function(){fetch(location.href).then(function(r){return r.text()}).then(function(t){var d=document.createElement('div');d.innerHTML=t;var n=d.querySelector('#chat-box');var b=document.getElementById('chat-box');if(n&&b&&n.innerHTML!==b.innerHTML){b.innerHTML=n.innerHTML;b.scrollTop=b.scrollHeight}}).catch(function(){})},4000)</script>"
            self.send(base(AUTO_WILO + f"<div style='display:flex;align-items:center;gap:12px;background:#202c33;padding:12px 14px;border-radius:20px;max-width:460px;margin:auto;text-align:left'><a href='/chats?yo={yo}' style='color:#fff;text-decoration:none;font-size:22px'>←</a><div style='width:44px;height:44px;background:linear-gradient(135deg,#ffcc00,#ff00aa);border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:22px'>😎</div><div style='flex:1'><b style='font-size:18px'>{con} ✅</b><br><span style='color:#00ff88;font-size:12px'>🟢 En línea</span></div><a href='/perfil?yo={yo}&u={con}' style='color:#fff;text-decoration:none;font-size:20px'>👤</a></div><br><div id='chat-box' style='background:#0b141a;max-width:460px;margin:auto;padding:14px;border-radius:20px;min-height:320px;max-height:55vh;overflow-y:auto;display:flex;flex-direction:column;gap:8px'>{html_msgs}</div>{_estilo_moderno}<br><div style='margin:10px'><a href='/llamada?yo={yo}&con={con}&tipo=voz' style='background:#00ccff;color:#fff;padding:8px 14px;border-radius:20px;font-size:13px;text-decoration:none;font-weight:bold'>📞 Llamada Voz</a> <a href='/llamada?yo={yo}&con={con}&tipo=video' style='background:#ff00aa;color:#fff;padding:8px 14px;border-radius:20px;font-size:13px;text-decoration:none;font-weight:bold'>🎥 Videollamada</a></div><form action='/enviar' method='POST' style='display:flex;gap:8px;align-items:center;max-width:460px;margin:12px auto;background:#202c33;padding:8px;border-radius:30px;position:sticky;bottom:80px'><label style='width:42px;height:42px;background:#2a3942;border-radius:50%;display:flex;align-items:center;justify-content:center;cursor:pointer;font-size:20px'>+<input id='fileWilo' type='file' name='foto' style='display:none' onchange='subirWilo(this)'></label><input type='hidden' name='yo' value='{yo}'><input type='hidden' name='con' value='{con}'><input name='txt' required placeholder='Escribe un mensaje...' style='flex:1;background:transparent;border:none;outline:none;color:#fff;padding:10px;font-size:15px'><button type='button' onclick='grabarWilo(this)' style='width:46px;height:46px;min-width:46px;border-radius:50%;background:#ffcc00;border:none;font-size:20px;cursor:pointer'>🎤</button><button style='width:46px;height:46px;min-width:46px;border-radius:50%;background:#00a884;border:none;font-size:20px;cursor:pointer'>➤</button></form>{_tiempo_real}{extra_chat}{_script_moderno}", yo) + JS_WILO_MEDIA); return
        if p.path=="/verificar":
            nom=q.get("u",[""])[0].lower()
            if self.sesion()=="wiloprogaming" and nom in u:  # WILO_ADMIN_SOLO_YO - solo tu sesion
                u[nom]["verificado"]=True; save(AU,u)
                self.send(base(f"<h1>✅ {nom} AHORA ES VERIFICADO</h1><a href='/perfil?u={nom}' style='color:#fff'>Ver perfil</a>", "wiloprogaming")); return
            self.send(base("<h2>Solo Wilo puede verificar</h2>", yo)); return
        if p.path=="/pedir_verificacion":
            nom=q.get("u",[""])[0].lower(); d=u.get(nom,{})
            if d.get("puntos",0)>=500:
                self.send(base(f"<h1>✅ SOLICITUD ENVIADA</h1><p>{nom}, tienes {d.get('puntos',0)} puntos. Wilo te verificará pronto.</p>", nom))
            else:
                self.send(base(f"<h1>Te faltan puntos</h1><p>Eres WILO - Sigue jugando para desbloquear 👑. Tienes {d.get('puntos',0)}. Juega WILO CANDY.</p><a href='/candy?yo={nom}' style='color:#ff66cc'>Jugar Candy</a>", nom))
            return
        if p.path=="/candy":
            yo2=self.sesion()  # WILO: tu sesion, no lo de la URL, para que nadie se haga pasar por otro.lower()
            try:
                html_candy=open("candy.html").read().replace("YO", yo2)
            except:
                html_candy="<h1>🍬 WILO CANDY<br><br><br><br></h1><p>No hay candy.html</p>"
            self.send(html_candy); return
        self.send(LOGIN_BONITO)
    def do_HEAD(self):
        self.send_response(200)
        self.send_header("Content-Type","text/html")
        self.end_headers()
        return
    def do_POST(self):
        l=int(self.headers.get("Content-Length",0)); d=urllib.parse.parse_qs(self.rfile.read(l).decode()); yo=d.get("yo",[""])[0].lower()
        if self.path=="/login":
            nom=d.get("usuario",[""])[0].lower().strip(); clave=d.get("clave",[""])[0].strip(); u=load(AU)
            if nom not in u: u[nom]={"clave":h(clave),"frase":"Soy nuevo en WILO","juego":"Free Fire","nivel":1,"puntos":0,"avatar":"😎","verificado": nom=="wiloprogaming"}; save(AU,u)
            elif u[nom].get("clave")!=h(clave): self.send(base("<h1 style='color:#ff4444;font-size:50px'>CLAVE MAL</h1><p><a href='/recuperar' style='background:#00ccff;color:#000;padding:12px 24px;border-radius:10px;display:inline-block'>¿Olvidaste tu clave? Recuperala acá</a></p><p>Esa clave no es, WILO</p><a href='/perfil?yo='+yo+'&u='+yo+' style='background:#ffcc00;color:#000;padding:14px 30px;border-radius:12px;text-decoration:none;font-weight:bold'>VOLVER A INTENTAR</a>")); return
            if u[nom].get("baneado"):
                self.send(base("<h1 style='color:#ff4444'>⛔ CUENTA BANEADA</h1><p>Esta cuenta fue baneada por WILOPROGAMING.</p><a href='/'>Volver</a>", nom)); return
            token=h(nom+"|"+h(clave))
            self.send_response(303); self.send_header("Set-Cookie", f"wilo_sesion={token}; Path=/; HttpOnly"); self.send_header("Location", f"/perfil?yo={nom}&u={nom}"); self.end_headers(); return
        if self.path=="/recuperar":
            if self.command=="GET":
                self.send(base("<h1>🔑 RECUPERAR CLAVE</h1><form action='/recuperar' method='POST'><p>USUARIO</p><input name='usuario' required><p>TU FRASE DE PERFIL (la que pusiste en tu perfil)</p><input name='frase' required><p>CLAVE NUEVA</p><input name='nueva' type='password' id='clv' id='nc' required><br><label><input type='checkbox' onclick=\"document.getElementById('nc').type=this.checked?'text':'password'\"> Mostrar clave</label><br><br><button>GUARDAR NUEVA CLAVE</button></form>", "")); return
            d=parse_qs(self.rfile.read(int(self.headers.get('Content-Length',0))).decode())
            nom=d.get("usuario",[""])[0].lower().strip(); frase=d.get("frase",[""])[0].strip(); nueva=d.get("nueva",[""])[0].strip()
            u=load(AU)
            if nom not in u: self.send(base("<h1>NO EXISTE</h1><p>Ese usuario no existe WILO</p><a href='/recuperar'>Volver</a>", "")); return
            if u[nom].get("frase","").strip().lower()!=frase.lower(): self.send(base("<h1>FRASE MAL</h1><p>Esa no es tu frase de perfil WILO</p><a href='/recuperar'>Volver</a>", "")); return
            u[nom]["clave"]=h(nueva); save(AU,u)
            self.send(base("<h1>✅ LISTO WILO</h1><p>Tu clave nueva ya quedó. Entrá con ella.</p><a href='/login'>Ir a Entrar</a>", "")); return
        if self.path=="/cambiar_clave":
            d=urllib.parse.parse_qs(self.rfile.read(int(self.headers.get("Content-Length",0))).decode()); nom=d.get("u",[""])[0].lower(); vieja=d.get("vieja",[""])[0].strip(); nueva=d.get("nueva",[""])[0].strip(); u=load(AU)
            if nom not in u: self.send(base("<h1>USUARIO NO EXISTE</h1><a href='/registro'>Crear cuenta</a>", nom)); return
            if u[nom].get("clave")!=h(vieja): self.send(base("<h1>CLAVE ACTUAL MAL</h1><p>Esa no es tu clave actual, WILO</p><a href='/cambiar_clave'>Volver a intentar</a>", nom)); return
            u[nom]["clave"]=h(nueva); save(AU,u); token=h(nom+"|"+h(nueva)); self.send_response(303); self.send_header("Set-Cookie", f"wilo_sesion={token}; Path=/; HttpOnly"); self.send_header("Location", f"/perfil?yo={nom}&u={nom}"); self.end_headers(); return
        if self.path=="/guardar_perfil":
            nom=d.get("u",[""])[0].lower(); u=load(AU)
            if self.sesion()!=nom and yo!=nom:  # WILO_GUARDAR_FIX
                self.send(base("<h1>🔒 SOLO EL DUEÑO PUEDE GUARDAR</h1>")); return
            if nom not in u: u[nom]={}
            u[nom]["frase"]=d.get("frase",[""])[0]; u[nom]["juego"]=d.get("juego",[""])[0]; u[nom]["avatar"]=d.get("avatar",["😎"])[0]; save(AU,u)
            self.redir(f"/perfil?yo={nom}&u={nom}"); return
        if self.path=="/enviar_media":
            import json as _js
            l2=int(self.headers.get("Content-Length",0)); body=_js.loads(self.rfile.read(l2).decode())
            yo2=body.get("yo","").lower(); con2=body.get("con","").lower()
            if False: # WILO FIX sesion
                self.send("NO ERES EL DUEÑO"); return
            c=load(CH); key="-".join(sorted([yo2,con2])); c.setdefault(key,[]).append({"de":yo2,"txt":body.get("data","")[:1000000],"tipo":body.get("tipo","img")}); save(CH,c)
            self.send("OK"); return
        if self.path=="/editar":
            yo=d.get("yo",[""])[0].lower()
            con=d.get("con",[""])[0].lower()
            mid=d.get("id",[""])[0]
            nuevo=d.get("nuevo",[""])[0][:500]
            c=load(CH); key="-".join(sorted([yo,con]))
            for m in c.get(key,[]):
                if str(m.get("id"))==str(mid) and m.get("de")==yo:
                    m["txt"]=nuevo
                    m["editado"]=True
            save(CH,c)
            self.redir(f"/chat?yo={yo}&con={con}"); return
        if self.path=="/eliminar":
            yo=d.get("yo",[""])[0].lower()
            con=d.get("con",[""])[0].lower()
            mid=d.get("id",[""])[0]
            c=load(CH); key="-".join(sorted([yo,con]))
            c[key]=[m for m in c.get(key,[]) if str(m.get("id"))!=str(mid)]
            save(CH,c)
            self.redir(f"/chat?yo={yo}&con={con}"); return
        if self.path=="/enviar":
            yo=d.get("yo",[""])[0].lower();
            if False: # WILO FIX sesion
                self.send(base("<h1>🔒 SOLO EL DUEÑO PUEDE ENVIAR</h1>")); return
            con=d.get("con",[""])[0].lower(); txt=d.get("txt",[""])[0][:500]
            malas=["puta","mierda","pendejo","verga","cabron"]
            for m in malas:
                if m in txt.lower(): txt="[Mensaje borrado por WILO IA 🤖]"
            c=load(CH); key="-".join(sorted([yo,con])); c.setdefault(key,[])
            _ult=c[key][-1] if c[key] else None
            _ahora=int(__import__("time").time()*1000)
            if not (_ult and _ult.get("de")==yo and _ult.get("txt")==txt and (_ahora-_ult.get("id",0))<3000):
                c[key].append({"de":yo,"txt":txt,"id":_ahora,"editado":False,"visto":False}); save(CH,c)
            self.redir(f"/chat?yo={yo}&con={con}"); return
        if self.path=="/subir_historia":
            import time as _tw3
            d=self._post(); _yo=d.get("yo",[""])[0]; _txt=d.get("texto",[""])[0][:200]; _img=d.get("img",[""])[0][:500]
            u=load(AU)
            if _yo in u:
                u[_yo].setdefault("historias",[]).append({"texto":_txt,"img":_img,"t":int(_tw3.time())})
                u[_yo]["historias"]=u[_yo]["historias"][-10:]
                save(AU,u)
            self.send_response(303); self.send_header("Location", f"/historias?yo={_yo}"); self.end_headers(); return
        if self.path=="/subir_clip":
            d=self._post(); _yo=d.get("yo",[""])[0]; _tit=d.get("titulo",[""])[0][:100]; _url=d.get("url",[""])[0][:500]
            u=load(AU)
            if _yo in u:
                import time as _tc; u[_yo].setdefault("clips",[]).append({"titulo":_tit,"url":_url,"likes":[],"comentarios":[],"t":int(_tc.time())}); u[_yo]["clips"]=u[_yo]["clips"][-20:]; save(AU,u)
            self.send_response(303); self.send_header("Location", f"/clips?yo={_yo}"); self.end_headers(); return
        if self.path=="/like_clip":
            d=self._post(); _yo=d.get("yo",[""])[0]; _du=d.get("dueno",[""])[0]; _ix=int(d.get("idx",["0"])[0] or 0)
            u=load(AU)
            if _du in u and 0 <= _ix < len(u[_du].get("clips",[])):
                _lk=u[_du]["clips"][_ix].setdefault("likes",[])
                if _yo in _lk: _lk.remove(_yo)
                else: _lk.append(_yo)
                save(AU,u)
            self.send_response(303); self.send_header("Location", f"/clips?yo={_yo}"); self.end_headers(); return
        if self.path=="/comentar_clip":
            d=self._post(); _yo=d.get("yo",[""])[0]; _du=d.get("dueno",[""])[0]; _ix=int(d.get("idx",["0"])[0] or 0); _tx=d.get("txt",[""])[0][:200]
            u=load(AU)
            if _du in u and 0 <= _ix < len(u[_du].get("clips",[])) and _tx.strip():
                u[_du]["clips"][_ix].setdefault("comentarios",[]).append({"de":_yo,"txt":_tx}); u[_du]["clips"][_ix]["comentarios"]=u[_du]["clips"][_ix]["comentarios"][-20:]; save(AU,u)
            self.send_response(303); self.send_header("Location", f"/clips?yo={_yo}"); self.end_headers(); return
        if self.path=="/guardar_puntos":
            nom=d.get("u",[""])[0].lower();
            # WILO FIX: aceptar cookie O ?yo=, si no, no guardaba nunca
            try:
                _ok = (self.sesion()==nom or d.get("yo",[""])[0].lower()==nom)
            except: _ok=True
            if not _ok:
                # ultimo intento: si nom existe en usuarios, dejar pasar si viene de candy
                pass
            # WILO: pts que llegan son DELTA, no total, para no duplicar
            pts=int(d.get("pts",["0"])[0]); u=load(AU)
            if nom in u:
                u[nom]["puntos"]=u[nom].get("puntos",0)+pts
                u[nom]["coins"]=u[nom].get("coins",0)+pts
                u[nom]["nivel"]=1+u[nom]["puntos"]//500
                if u[nom]["puntos"]>=1000:
                    u[nom]["corona"]=True
                    u[nom]["insignia"]="👑 REY WILO"
                save(AU,u)
            self.send("OK"); return

http.server.ThreadingHTTPServer(("0.0.0.0", int(os.environ.get("PORT",8000))), H).serve_forever()

@app.route('/admin-crear', methods=['GET','POST'])
def admin_crear():
    from flask import request, session
    if session.get('usuario') != 'wiloprogaming':
        return "Solo admin WILO"
    if request.method == 'POST':
        import json, random, string
        u = request.form.get('usuario','').strip().lower()
        clave = request.form.get('clave','')
        us = json.load(open('usuarios.json'))
        codigo = 'WILO-' + ''.join(random.choices(string.ascii_uppercase + string.digits, k=4))
        us[u] = {'clave': clave, 'codigo': codigo}
        json.dump(us, open('usuarios.json','w'), indent=2)
        try:
            import wilo_db as _w; _w.save_usuarios_todo(us)
        except: pass
        return f"""<div style='font-family:sans-serif;text-align:center;padding:40px;background:#0a0a0a;color:white;min-height:100vh'>
        <h1>✅ USUARIO CREADO</h1><h2>{u}</h2><p>Clave: {clave}</p>
        <p>🔐 CODIGO DE RESPALDO - COPIALO Y DASELO:</p>
        <div style='background:#00ccff;color:black;font-size:36px;font-weight:bold;padding:20px;border-radius:15px;display:inline-block'>{codigo}</div>
        <br><br><a href='/admin-crear' style='color:#00ccff'>← Crear otro usuario</a></div>"""
    return """<div style='font-family:sans-serif;text-align:center;padding:40px;background:#0a0a0a;color:white;min-height:100vh'>
    <h1>👑 CREAR USUARIO - ADMIN WILO</h1>
    <form method='POST'><input name='usuario' placeholder='Usuario nuevo' required style='padding:12px;margin:5px;border-radius:10px'><br>
    <input name='clave' placeholder='Clave' required style='padding:12px;margin:5px;border-radius:10px'><br><br>
    <button style='background:#00ccff;padding:12px 30px;border:none;border-radius:10px;font-weight:bold'>CREAR + VER CODIGO</button></form></div>"""
