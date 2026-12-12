APP_VERSION='2026-12-11-v5'
APP_VERSION_MSG='WILO SE ACTUALIZO! Por tu seguridad inicia sesion de nuevo. Tus datos estan seguros.'
import http.server, json, os, html, urllib.parse, hashlib, urllib.request
VERSION="WILOPROGAMING FINAL - WILO CANDY + IA + VERIFICADOS"
AU="usuarios.json"; CH="chats.json"
AVATARES=["😎","🦁","🐺","🔥","👑","🤖","👽","🦸","🐉","🎮","🍓","💎"]
DULCES=["🍓","🍋","🍇","🍊","💎","⭐"]
def load(f):
    if not os.path.exists(f): return {}
    try: return json.load(open(f))
    except: return {}
def save(f,d): json.dump(d, open(f,"w"))
def h(p): return hashlib.sha256(p.encode()).hexdigest()
def base(contenido, yo=None):
    yo=yo or ''
    return "<html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>WILO</title><style>body{margin:0;background:#0f0f1e;color:#fff;font-family:Arial;text-align:center;padding-bottom:80px}header{background:linear-gradient(90deg,#ffcc00,#ff00aa,#7b00ff);padding:12px}header b{font-size:24px}nav a{background:rgba(255,255,255,0.3);color:#fff;padding:7px 12px;border-radius:20px;text-decoration:none;font-size:13px;margin:2px;display:inline-block}.aviso{background:#ffcc00;color:#000;padding:10px;font-weight:bold;font-size:14px}.barra{position:fixed;bottom:0;left:0;right:0;background:#111;border-top:2px solid #ffcc00;display:flex;justify-content:space-around;padding:12px 0}.barra a{color:#fff;text-decoration:none;font-size:13px}</style></head><body><header><b>👑 WILO</b><br><nav><a href='/'>🏠 Inicio</a><a href='/buscar'>🔍 Buscar</a><a href='/chats?yo="+yo+"'>💬 Chats</a><a href='/ranking'>🏆 Ranking</a><a href='/perfil?u="+yo+"'>👤 Perfil</a></nav></header><div class='aviso'>👑 WILO SE ACTUALIZO - Si te pide login de nuevo es por tu seguridad</div><div style='max-width:460px;margin:auto;padding:12px'>"+contenido+"</div><div class='barra'><a href='/'>🏠<br>Inicio</a><a href='/buscar'>🔍<br>Buscar</a><a href='/chats?yo="+yo+"'>💬<br>Chats</a><a href='/perfil?u="+yo+"'>👤<br>Perfil</a></div><script>try{var v=localStorage.getItem('wilo_version');var actual='2026-12-11-v5';if(v && v!==actual){alert('👑 WILO SE ACTUALIZO!\n\nPor tu seguridad inicia sesion de nuevo para usar la nueva version. Tus datos estan seguros.');localStorage.setItem('wilo_version',actual);location.href='/login?motivo=actualizacion';}else{localStorage.setItem('wilo_version',actual);}}catch(e){}</script></body></html>"
def es_verificado(u, nom):
    if nom=='wiloprogaming' or nom=='wilo': return True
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
        self.send_response(200); self.send_header("Content-type","text/html; charset=utf-8"); self.end_headers(); self.wfile.write(t.encode())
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
        self.send_response(303); self.send_header("Location",loc); self.end_headers()
    def do_GET(self):
        u=load(AU); c=load(CH); p=urllib.parse.urlparse(self.path); q=urllib.parse.parse_qs(p.query); yo=q.get("yo",[""])[0].lower()
        if p.path=="/bajar":
            url=q.get("url",[""])[0].strip()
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
                self.send(base(f"<h2>No se pudo descargar</h2><p style='color:#ff6666'>{html.escape(str(e)[:200])}</p><a href='/descargar?yo={yo}' style='color:#fff'>Volver</a>", yo)); return
        if p.path=="/seguir":
            import json as _j
            _yo=q.get("yo",[""])[0]
            _con=q.get("con",[""])[0]
            try:
                _u=_j.load(open("usuarios.json"))
            except:
                _u={}
            if _yo in _u and _con in _u:
                _u[_yo].setdefault("siguiendo",[])
                if _con not in _u[_yo]["siguiendo"]:
                    _u[_yo]["siguiendo"].append(_con)
                _u[_con].setdefault("seguidores",[])
                if _yo not in _u[_con]["seguidores"]:
                    _u[_con]["seguidores"].append(_yo)
                _j.dump(_u, open("usuarios.json","w"), indent=2, ensure_ascii=False)
            self.send_response(303)
            self.send_header("Location", "/buscar?yo="+_yo)
            self.end_headers()
            return
        if p.path.startswith("/uploads/"):
            import os
            fp=p.path[1:]
            if os.path.exists(fp):
                data=open(fp,"rb").read()
                ext=fp.split(".")[-1].lower()
                ct="image/jpeg" if ext in ["jpg","jpeg"] else "image/png" if ext=="png" else "video/mp4" if ext=="mp4" else "audio/mpeg" if ext=="mp3" else "application/octet-stream"
                self.send_bytes(data, ct); return
            self.send("No existe"); return
        if p.path=="/llamada":
            yo=q.get("yo",[""])[0]; con=q.get("con",[""])[0]; tipo=q.get("tipo",["voz"])[0]
            sala="-".join(sorted([yo,con]))
            html=f"""
            <h1>{'📞 Llamada Voz' if tipo=='voz' else '🎥 Videollamada'}</h1><p>{yo} ↔ {con}</p>
            <video id='yo_v' autoplay muted playsinline style='width:45%;background:#000;border-radius:15px'></video>
            <video id='otro_v' autoplay playsinline style='width:45%;background:#000;border-radius:15px'></video><br><br>
            <button id='btn' style='background:#00ff88;padding:15px 25px;border-radius:20px;font-weight:bold;font-size:18px'>📞 UNIRME A LA LLAMADA</button>
            <p id='estado'>Esperando que entres...</p>
            <a href='/chat?yo={yo}&con={con}' style='color:#ffcc00'>⬅️ Volver al chat</a>
            <script>
            var sala="{sala}"; var tipo="{tipo}"; var pc=null; var local=null;
            async function unirse(){{
              document.getElementById('estado').innerText='Buscando cámara/micrófono...';
              try{{ local=await navigator.mediaDevices.getUserMedia({{audio:true, video: tipo=='video'}}); }}catch(e){{ alert('Debes permitir micrófono/cámara y usar HTTPS'); return; }}
              document.getElementById('yo_v').srcObject=local;
              pc=new RTCPeerConnection({{iceServers:[{{urls:'stun:stun.l.google.com:19302'}}]}});
              local.getTracks().forEach(tr=>pc.addTrack(tr,local));
              pc.ontrack=e=>{{ document.getElementById('otro_v').srcObject=e.streams[0]; document.getElementById('estado').innerText='✅ CONECTADO - Hablando ahora'; }};
              pc.onicecandidate=e=>{{ if(e.candidate) fetch('/senal?room='+sala,{{method:'POST',body:JSON.stringify({{tipo:'ice',data:e.candidate,from:'{yo}'}})}}); }};
              setInterval(async ()=>{{
                let r=await fetch('/senal?room='+sala+'&yo={yo}'); let msgs=await r.json();
                for(let m of msgs){{
                  if(m.from=='{yo}') continue;
                  if(m.tipo=='offer'){{ await pc.setRemoteDescription(new RTCSessionDescription(m.data)); let ans=await pc.createAnswer(); await pc.setLocalDescription(ans); fetch('/senal?room='+sala,{{method:'POST',body:JSON.stringify({{tipo:'answer',data:ans,from:'{yo}'}})}}); }}
                  if(m.tipo=='answer'){{ await pc.setRemoteDescription(new RTCSessionDescription(m.data)); }}
                  if(m.tipo=='ice'){{ try{{await pc.addIceCandidate(new RTCIceCandidate(m.data));}}catch(e){{}} }}
                }}
              }},1500);
              let offer=await pc.createOffer(); await pc.setLocalDescription(offer);
              fetch('/senal?room='+sala,{{method:'POST',body:JSON.stringify({{tipo:'offer',data:offer,from:'{yo}'}})}});
              document.getElementById('estado').innerText='⏳ Esperando a '+ "{con}" +'... Dile que entre al mismo botón';
            }}
            document.getElementById('btn').onclick=unirse;
            </script>
            """
            self.send(base(html, yo)); return
        if p.path=="/senal":
            import json as _j
            room=q.get("room",[""])[0]; yo2=q.get("yo",[""])[0]
            if not hasattr(self.server,"senal"): self.server.senal={{}}
            if self.command=="POST":
                ln=int(self.headers.get("Content-Length",0)); body=self.rfile.read(ln).decode() if ln else "{{}}"
                try: msg=_j.loads(body)
                except: msg={{}}
                self.server.senal.setdefault(room,[]).append(msg)
                self.send_bytes(b'OK',"text/plain"); return
            else:
                msgs=self.server.senal.get(room,[])
                # limpiar para no repetir infinitamente, pero dejar offer
                self.send_bytes(_j.dumps(msgs).encode(),"application/json"); return
        if p.path=="/chats":
            import json as _j
            _yo=q.get("yo",[""])[0] or self.sesion() or ""
            _q=q.get("q",[""])[0].lower()
            try: _u=_j.load(open("usuarios.json"))
            except: _u={}
            _d=_u.get(_yo,{})
            _sig=_d.get("siguiendo",[])
            _seg=_d.get("seguidores",[])
            _todos=[k for k in _u.keys() if k!=_yo]
            _f=lambda L: [x for x in L if _q in x.lower()] if _q else L
            _av=lambda x: _u.get(x,{}).get("avatar","😎")
            _card=lambda x, btn: "<div style='background:linear-gradient(135deg,#1a1a2e,#16213e);border:1px solid #ffcc00;border-radius:18px;padding:14px;margin:10px auto;max-width:420px;display:flex;align-items:center;gap:12px;box-shadow:0 8px 25px rgba(255,204,0,0.25)'><div style='font-size:38px'>"+_av(x)+"</div><div style='flex:1;text-align:left'><b style='color:#fff;font-size:18px'>"+x+"</b><br><span style='color:#00ff88;font-size:13px'>● En linea</span></div>"+btn+"</div>"
            _b=lambda x: "<a href='/chat?yo="+_yo+"&con="+x+"' style='background:linear-gradient(90deg,#ffcc00,#ff9900);color:#000;padding:10px 18px;border-radius:20px;text-decoration:none;font-weight:bold;box-shadow:0 4px 15px rgba(255,204,0,0.5)'>💬 Chatear</a>"
            _s1="".join([_card(x, _b(x)) for x in _f(_sig)]) or "<p style='color:#aaa'>Aun no sigues a nadie. Busca y dale Seguir.</p>"
            _s2="".join([_card(x, _b(x)) for x in _f(_seg)]) or "<p style='color:#aaa'>Nadie te sigue aun.</p>"
            _s3="".join([_card(x, "<a href='/seguir?yo="+_yo+"&con="+x+"' style='background:#fff;color:#000;padding:10px 14px;border-radius:20px;text-decoration:none;font-weight:bold;margin-right:6px'>+ Seguir</a> "+_b(x)) for x in _f(_todos)]) or "<p style='color:#aaa'>No hay mas gente en la web.</p>"
            _h="<div style='background:linear-gradient(180deg,#0f0f1e,#1a1a2e);padding:20px 10px;border-radius:20px'><h1 style='color:#ffcc00;font-size:32px;margin:0'>💬 MIS CHATS</h1><p style='color:#fff'>Hola, <b>"+_yo+"</b> 👑</p><form action='/chats' style='background:#222;padding:12px;border-radius:20px;max-width:420px;margin:12px auto'><input name='q' value='"+_q+"' placeholder='🔍 Buscar por nombre...' style='width:70%;padding:12px;border-radius:15px;border:none'><input type='hidden' name='yo' value='"+_yo+"'><button style='background:#ffcc00;padding:12px 16px;border-radius:15px;border:none;font-weight:bold'>Buscar</button></form><h2 style='color:#00ff88'>✅ Los que sigo ("+str(len(_sig))+")</h2>"+_s1+"<h2 style='color:#00ccff'>👥 Mis seguidores ("+str(len(_seg))+")</h2>"+_s2+"<h2 style='color:#ff66cc'>🌍 Gente de la web</h2>"+_s3+"</div>"
            self.send(base(_h, _yo))
            return
        if p.path=="/cambiar_clave":
            self.send(base(f"<h1>🔑 CAMBIAR CONTRASENA</h1><form action='/cambiar_clave' method='POST'><input type='hidden' name='u' value='{yo}'><p>CLAVE ACTUAL</p><input name='vieja' type='password' required><p>CLAVE NUEVA</p><input name='nueva' type='password' required><br><br><button>GUARDAR NUEVA CLAVE</button></form>", yo)); return
        if p.path=="/quien_soy":
            _s=self.sesion()
            self.send(f"<h1>QUIEN SOY</h1><p>Sesion cookie: {_s}</p><p>Yo en menu: {yo}</p><p>Si aqui dice None, NO estas logueado. Ve a / y entra de nuevo.</p><a href='/'>Ir a login</a>")
            return
        if p.path=="/salir":
            self.send_response(303); self.send_header("Set-Cookie", "wilo_sesion=; Path=/; Max-Age=0"); self.send_header("Location", "/"); self.end_headers(); return
        if p.path=="/descargar":
            self.send(base(f"<h1 style='color:#ffcc00'>⬇️ DESCARGAR POR URL</h1><p>Pega la URL de TU archivo y descárgalo sin publicidad</p><form action='/bajar' method='GET' style='background:#111;padding:20px;border-radius:15px;max-width:400px;margin:auto'><input type='hidden' name='yo' value='{yo}'><p>URL DEL ARCHIVO</p><input name='url' required placeholder='https://ejemplo.com/mi-video.mp4' style='width:100%;padding:12px;border-radius:10px'><br><br><button style='background:#ffcc00;padding:12px;width:100%;border-radius:10px;font-weight:bold'>⬇️ DESCARGAR AHORA</button></form><br><div style='background:#111;padding:15px;border-radius:15px;max-width:400px;margin:auto;text-align:left'><p>✅ Funciona con: MP4, MP3, JPG, PNG, PDF, ZIP</p><p>✅ Sin anuncios</p><p>⚠️ Solo tu contenido o contenido sin copyright</p></div>", yo)); return
        if p.path=="/perfil":
            nom=q.get("u",["wiloprogaming"])[0].lower(); d=u.get(nom,{"frase":"Soy nuevo en WILO","juego":"Free Fire","nivel":1,"puntos":0,"avatar":"😎"})
            ver="✅ VERIFICADO WILO PRO 👑" if (nom=="wiloprogaming" or es_verificado(u,nom)) else f"<a href='/pedir_verificacion?u={nom}' style='color:#00ccff'>Solicitar verificación (Eres WILO - Todo desbloqueado 👑)</a>"
            ia=ia_consejo(u,nom)
            extra=""
            if yo=="wiloprogaming" and nom!="wiloprogaming":
                extra=f"<br><a href='/verificar?admin=wilo&u={nom}' style='background:#ffcc00;color:#000;padding:10px;border-radius:10px;text-decoration:none;font-weight:bold'>✅ VERIFICAR A {nom}</a>"
            ses=self.sesion()
            btn_editar=f"<a href='/editar?u={nom}' style='background:#ffcc00;color:#000;padding:10px 18px;border-radius:10px;text-decoration:none;font-weight:bold'>EDITAR MI PERFIL</a>" if ses==nom else f"<p style='color:#888'>🔒 Solo {nom} puede editar este perfil</p>"
            ia_limpio=ia.replace('🤖 WILO IA:','').replace('🤖 WILO IA','').replace('WILO IA:','').strip()
            _hermoso = f"<div style='max-width:430px;margin:auto;background:linear-gradient(180deg,#1a0033,#0f0f1e);border-radius:25px;overflow:hidden;border:2px solid #ffcc00;box-shadow:0 10px 40px rgba(255,204,0,0.4)'><div style='background:linear-gradient(90deg,#ffcc00,#ff00aa,#7b00ff);padding:30px 10px 45px;text-align:center'><span style='font-size:22px'>✨ 👑 WILO PRO 👑 ✨</span></div><div style='margin-top:-35px;text-align:center'><div style='width:110px;height:110px;margin:auto;background:#111;border:4px solid #ffcc00;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:60px;box-shadow:0 0 25px #ffcc00'>{html.escape(d.get('avatar','😎'))}</div><h2 style='color:#fff;font-size:28px;margin:8px 0 2px'>{nombre_html(u,nom)}</h2><p style='color:#ffcc00;font-weight:bold;margin:0'>{ver}</p><p style='color:#fff;background:rgba(255,255,255,0.1);display:inline-block;padding:8px 16px;border-radius:20px;margin-top:10px'>💬 {html.escape(d.get('frase',''))}</p></div><div style='display:flex;gap:10px;padding:15px'><div style='flex:1;background:#222;border-radius:15px;padding:12px;text-align:center'><div style='font-size:24px'>🎮</div><b style='color:#fff'>{html.escape(d.get('juego',''))}</b><br><span style='color:#aaa;font-size:12px'>JUEGO</span></div><div style='flex:1;background:#222;border-radius:15px;padding:12px;text-align:center'><div style='font-size:24px'>⭐</div><b style='color:#ffcc00;font-size:20px'>Nivel {d.get('nivel',1)}</b><br><span style='color:#aaa;font-size:12px'>NIVEL</span></div><div style='flex:1;background:#222;border-radius:15px;padding:12px;text-align:center'><div style='font-size:24px'>🍬</div><b style='color:#ff66cc;font-size:20px'>{d.get('puntos',0)}</b><br><span style='color:#aaa;font-size:12px'>PUNTOS</span></div></div><div style='margin:0 15px 15px;background:linear-gradient(135deg,#2a0055,#1a1a2e);border:1px solid #7b00ff;padding:14px;border-radius:15px;text-align:left'><span style='color:#fff'>🤖 {ia_limpio}</span></div><div style='padding:0 15px 20px;text-align:center'>{extra}<div style='margin:10px 0'>{btn_editar}</div><a href='/candy?yo={nom}' style='display:block;background:linear-gradient(90deg,#ff00aa,#ff66cc);color:#fff;padding:16px;border-radius:20px;text-decoration:none;font-weight:bold;font-size:18px;box-shadow:0 6px 20px rgba(255,0,170,0.5)'>🍬 JUGAR WILO CANDY 🍬</a><p style='color:#666;font-size:12px;margin-top:12px'>WILO - La red de los gamers 👑</p></div></div>"
            self.send(base(_hermoso, yo if yo else nom)); return
        if p.path=="/editar":
            nom=q.get("u",[""])[0].lower(); d=u.get(nom,{})
            if self.sesion()!=nom:
                self.send(base("<h1>🔒 SOLO EL DUEÑO PUEDE EDITAR</h1><p>Inicia sesion con tu cuenta para editar tu perfil.</p><a href='/'>Ir a login</a>", yo)); return
            opts="".join([f"<label style='display:inline-block;margin:5px;background:#222;padding:10px;border-radius:10px'><input type='radio' name='avatar' value='{a}'> <span style='font-size:28px'>{a}</span></label>" for a in AVATARES])
            self.send(base(f"<h1 style='color:#ffcc00'>✏️ EDITAR PERFIL</h1><form action='/guardar_perfil' method='POST' style='background:#111;padding:20px;border-radius:15px;max-width:380px;margin:auto'><input type='hidden' name='u' value='{nom}'><p>ELIGE TU AVATAR</p>{opts}<p>FRASE</p><input name='frase' value='{html.escape(d.get('frase',''))}' style='width:100%;padding:12px;border-radius:10px'><p>JUEGO</p><input name='juego' value='{html.escape(d.get('juego',''))}' style='width:100%;padding:12px;border-radius:10px'><br><br><button style='background:#ffcc00;padding:12px;width:100%;border-radius:10px;font-weight:bold'>GUARDAR</button></form>", nom)); return
        if p.path=="/buscar":
            # FILTRAR_BUSCAR_OK
            _qb=q.get("q",[""])[0].lower()
            yo=self.sesion() or yo
            def orden(x):
                v=x[1]; return (-(1 if es_verificado(u,x[0]) else 0), -v.get("puntos",0))
            lista="".join([f"<p>{nombre_html(u,k)} - {html.escape(v.get('juego',''))} | {v.get('puntos',0)} pts | <a href='/perfil?u={k}' style='color:#00ccff'>Ver</a> | <a href='/seguir?yo={yo}&con={k}' style='color:#ffcc00'>Seguir</a> | <a href='/chat?yo={yo}&con={k}' style='color:#00ff88'>Chatear</a></p>" for k,v in sorted([x for x in u.items() if _qb in x[0].lower()], key=orden)]) or "<p>Aún no hay usuarios.</p>"
            self.send(base(f"<h1 style='color:#00ccff'>🔍 BUSCAR AMIGOS</h1><form action='/buscar' method='GET' style='max-width:400px;margin:15px auto;display:flex;gap:8px'><input name='q' value='{ _qb }' placeholder='🔍 Buscar por nombre de usuario...' style='flex:1;padding:14px;border-radius:20px;border:2px solid #ffcc00;background:#111;color:#fff;font-size:16px'><button style='background:#ffcc00;color:#000;padding:14px 20px;border:none;border-radius:20px;font-weight:bold;font-size:16px'>Buscar</button></form><p style='color:#aaa;text-align:center'>Escribe el nombre y dale Buscar - Te salen Ver | Seguir | Chatear</p><p>Los verificados ✅ salen primero</p><div style='background:#111;padding:15px;border-radius:15px;max-width:420px;margin:15px auto'>{lista}</div>", yo)); return
        if p.path=="/ranking":
            rank=sorted(u.items(), key=lambda x: -x[1].get("puntos",0))[:10]
            html_r="".join([f"<p>#{i+1} {nombre_html(u,k)} - {v.get('puntos',0)} pts - Nivel {v.get('nivel',1)}</p>" for i,(k,v) in enumerate(rank)]) or "<p>Sin puntos aún. Juega WILO CANDY.</p>"
            self.send(base(f"<h1 style='color:#ffcc00'>🏆 RANKING WILO</h1><div style='background:#111;padding:15px;border-radius:15px;max-width:420px;margin:auto'>{html_r}</div>", yo)); return
        if p.path=="/chat":
            # CHAT PRIVADO WILO - solo yo puede ver su chat
            _yo=q.get('yo',[''])[0]
            _con=q.get('con',[''])[0]
            _ses=self.headers.get('Cookie','')
            yo=self.sesion() or _yo
            if not yo:
                self.send(base("<h1>🔒 INICIA SESION PARA CHATEAR</h1><p>Solo el dueño puede ver sus mensajes.</p><a href='/'>Ir a login</a>", yo)); return
            if yo!=_yo and yo!=_con:
                self.send(base("<h1>🔒 CHAT PRIVADO</h1><p>Solo tu puedes ver este chat.</p><a href='/'>Ir a login</a>", yo)); return
            if _yo==_con:
                self.send(base("<h1>😅 NO PUEDES CHATEAR CONTIGO MISMO</h1><p>Este es tu propio perfil. Busca a otra persona en Buscar o Mis Chats.</p><a href='/chats?yo="+yo+"'>Ir a Mis Chats</a>", yo)); return
            con=q.get("con",[""])[0].lower(); key="-".join(sorted([yo,con])); msgs=c.get(key,[])
            def fmt(m):
                col="#ffcc00" if es_verificado(u,m['de']) else "#fff"
                tipo=m.get('tipo','txt')
                txt=m.get('txt','')
                # NUEVO: si el txt trae [FOTO:/uploads/...] mostrar imagen
                import re as _re
                mm=_re.search(r'\[FOTO:(.*?)\]', txt)
                if mm:
                    url=mm.group(1)
                    limpio=txt.replace(mm.group(0),'')
                    return f"<p><b style='color:{col}'>{m['de']}:</b> {limpio}<br><img src='{url}' style='max-width:90%;border-radius:12px;margin-top:6px'><br><a href='{url}' style='color:#00ccff'>⬇️ Ver / Descargar</a></p>"
                if tipo=='img':
                    return f"<p style='text-align:left'><b style='color:{col}'>{html.escape(m['de'])}:</b><br><img src='{m['txt']}' style='max-width:100%;border-radius:12px'></p>"
                if tipo=='video':
                    return f"<p style='text-align:left'><b style='color:{col}'>{html.escape(m['de'])}:</b><br><video src='{m['txt']}' controls style='max-width:100%;border-radius:12px'></video></p>"
                if tipo=='voz':
                    return f"<p style='text-align:left'><b style='color:{col}'>{html.escape(m['de'])}:</b><br><audio src='{m['txt']}' controls></audio></p>"
                return f"<p style='text-align:left'><b style='color:{col}'>{html.escape(m['de'])} {'✅' if es_verificado(u,m['de']) else ''}:</b> {html.escape(m['txt'])}</p>"
            html_msgs="".join([fmt(m) for m in msgs])
            try:
                extra_chat=open("chat_pro.html").read().replace("__YO__",yo).replace("__CON__",con)
            except:
                extra_chat="<p>Chat basico</p>"
            html_msgs=html_msgs or "<p>Sin mensajes. ¡Sé el primero!</p>"
            self.send(base(f"<h1 style='color:#00ff88'>💬 CHAT PRIVADO</h1><p>{yo} ↔ {con}</p><div id='auto_chat_refresh' style='background:#111;max-width:400px;margin:auto;padding:15px;border-radius:15px;min-height:180px'>{html_msgs}</div><br><div style='margin:10px'><a href='/llamada?yo={yo}&con={con}&tipo=voz' style='background:#00ccff;color:#fff;padding:10px 14px;border-radius:20px;text-decoration:none;font-weight:bold'>📞 Llamada Voz</a> <a href='/llamada?yo={yo}&con={con}&tipo=video' style='background:#ff00aa;color:#fff;padding:10px 14px;border-radius:20px;text-decoration:none;font-weight:bold'>🎥 Videollamada</a></div><form action='/enviar' method='POST' enctype='multipart/form-data'><input type='file' name='foto' accept='image/*,.pdf,.zip,.mp3,.mp4' style='background:#222;color:#fff;padding:8px;border-radius:10px;width:90%'><br><br><input type='hidden' name='yo' value='{yo}'><input type='hidden' name='con' value='{con}'><input name='txt' placeholder='Escribe o solo manda foto...' style='padding:12px;width:65%;border-radius:10px'><button style='background:#00ff88;padding:12px;border-radius:10px;font-weight:bold'>ENVIAR</button></form>{extra_chat}<script>setTimeout(function(){location.reload()},4000)</script>", yo)); return
        if p.path=="/verificar":
            admin=q.get("admin",[""])[0].lower(); nom=q.get("u",[""])[0].lower()
            if admin=="wiloprogaming" and nom in u:
                u[nom]["verificado"]=True; save(AU,u)
                self.send(base(f"<h1>✅ {nom} AHORA ES VERIFICADO</h1><a href='/perfil?u={nom}' style='color:#fff'>Ver perfil</a>", "wiloprogaming")); return
            self.send(base("<h2>Solo Wilo puede verificar</h2>", yo)); return
        if p.path=="/pedir_verificacion":
            nom=q.get("u",[""])[0].lower(); d=u.get(nom,{})
            if d.get("puntos",0)>=500:
                self.send(base(f"<h1>✅ SOLICITUD ENVIADA</h1><p>{nom}, tienes {d.get('puntos',0)} puntos. Wilo te verificará pronto.</p>", nom))
            else:
                self.send(base(f"<h1>Te faltan puntos</h1><p>Eres WILO - Todo desbloqueado 👑. Tienes {d.get('puntos',0)}. Juega WILO CANDY.</p><a href='/candy?yo={nom}' style='color:#ff66cc'>Jugar Candy</a>", nom))
            return
        if p.path=="/candy":
            yo2=q.get("yo",["wiloprogaming"])[0].lower()
            try:
                html_candy=open("candy.html").read().replace("YO", yo2)
            except:
                html_candy="<h1>🍬 WILO CANDY</h1><p>No hay candy.html</p>"
            self.send(base(html_candy, yo2)); return
        self.send(base(f"<h1 style='color:#ffcc00;font-size:55px'>WP</h1><h1>WILOPROGAMING</h1><h2>SUPER RED SOCIAL + WILO CANDY</h2><form action='/login' method='POST' style='background:#111;padding:20px;border-radius:15px;max-width:350px;margin:auto'><p>USUARIO</p><input name='usuario' required style='width:100%;padding:12px;border-radius:10px'><p>CLAVE</p><input name='clave' type='password' required style='width:100%;padding:12px;border-radius:10px'><br><br><button style='background:#ffcc00;padding:12px;width:100%;border:none;border-radius:10px;font-weight:bold'>ENTRAR / CREAR</button></form><br><p>🍬 WILO CANDY Original | ✅ Verificados | 🤖 WILO IA | ⬇️ Descargar por URL</p>"))
    def do_POST(self):
        l=int(self.headers.get("Content-Length",0)); d=urllib.parse.parse_qs(self.rfile.read(l).decode())
        if self.path=="/login":
            nom=d.get("usuario",[""])[0].lower().strip(); clave=d.get("clave",[""])[0]; u=load(AU)
            if nom not in u: u[nom]={"clave":h(clave),"frase":"Soy nuevo en WILO","juego":"Free Fire","nivel":1,"puntos":0,"avatar":"😎","verificado": nom=="wiloprogaming"}; save(AU,u)
            elif u[nom].get("clave")!=h(clave): self.send(base("<h1 style='color:#ff4444;font-size:50px'>CLAVE MAL</h1><p>Esa clave no es, WILO</p><a href='/' style='background:#ffcc00;color:#000;padding:14px 30px;border-radius:12px;text-decoration:none;font-weight:bold'>VOLVER A INTENTAR</a>")); return
            token=h(nom+"|"+h(clave))
            self.send_response(303); self.send_header("Set-Cookie", f"wilo_sesion={token}; Path=/; HttpOnly"); self.send_header("Location", f"/perfil?u={nom}"); self.end_headers(); return
        if self.path=="/cambiar_clave":
            d=urllib.parse.parse_qs(self.rfile.read(int(self.headers.get("Content-Length",0))).decode()); nom=d.get("u",[""])[0].lower(); vieja=d.get("vieja",[""])[0]; nueva=d.get("nueva",[""])[0]; u=load(AU)
            if nom not in u: self.send(base("<h1>USUARIO NO EXISTE</h1><a href='/registro'>Crear cuenta</a>", nom)); return
            if u[nom].get("clave")!=h(vieja): self.send(base("<h1>CLAVE ACTUAL MAL</h1><p>Esa no es tu clave actual, WILO</p><a href='/cambiar_clave'>Volver a intentar</a>", nom)); return
            u[nom]["clave"]=h(nueva); save(AU,u); token=h(nom+"|"+h(nueva)); self.send_response(303); self.send_header("Set-Cookie", f"wilo_sesion={token}; Path=/; HttpOnly"); self.send_header("Location", f"/perfil?u={nom}"); self.end_headers(); return
        if self.path=="/guardar_perfil":
            nom=d.get("u",[""])[0].lower(); u=load(AU)
            if self.sesion()!=nom:
                self.send(base("<h1>🔒 SOLO EL DUEÑO PUEDE GUARDAR</h1>")); return
            if nom not in u: u[nom]={}
            u[nom]["frase"]=d.get("frase",[""])[0]; u[nom]["juego"]=d.get("juego",[""])[0]; u[nom]["avatar"]=d.get("avatar",["😎"])[0]; save(AU,u)
            self.redir(f"/perfil?u={nom}"); return
        if self.path=="/enviar_media":
            import json as _js
            l2=int(self.headers.get("Content-Length",0)); body=_js.loads(self.rfile.read(l2).decode())
            yo2=body.get("yo","").lower(); con2=body.get("con","").lower()
            if self.sesion()!=yo2:
                self.send("NO ERES EL DUEÑO"); return
            c=load(CH); key="-".join(sorted([yo2,con2])); c.setdefault(key,[]).append({"de":yo2,"txt":body.get("data","")[:6000000],"tipo":body.get("tipo","img")}); save(CH,c)
            self.send("OK"); return
        if self.path=="/enviar":
            import cgi, os, time
            # Si viene con foto (multipart), leer con cgi
            ctype=self.headers.get("Content-Type","")
            foto_url=""
            if "multipart" in ctype:
                form=cgi.FieldStorage(fp=self.rfile, headers=self.headers, environ={'REQUEST_METHOD':'POST','CONTENT_TYPE':ctype})
                yo=(form.getvalue("yo") or "").lower()
                con=(form.getvalue("con") or "").lower()
                txt=(form.getvalue("txt") or "")[:500]
                if "foto" in form and hasattr(form["foto"],"filename") and form["foto"].filename:
                    os.makedirs("uploads", exist_ok=True)
                    fn=str(int(time.time()))+"_"+os.path.basename(form["foto"].filename).replace(" ","_")
                    data=form["foto"].file.read()
                    open("uploads/"+fn,"wb").write(data)
                    foto_url="/uploads/"+fn
                    if not txt: txt="[FOTO]"
                    else: txt=txt+f" [FOTO:{foto_url}]"
                d={"yo":[yo],"con":[con],"txt":[txt]}
            else:
                yo=d.get("yo",[""])[0].lower()
                con=d.get("con",[""])[0].lower(); txt=d.get("txt",[""])[0][:500] if "txt" in d else ""
            if self.sesion()!=yo:
                self.send(base("<h1>🔒 SOLO EL DUEÑO PUEDE ENVIAR</h1>")); return
            malas=["puta","mierda","pendejo","verga","cabron"]
            for m in malas:
                if m in txt.lower(): txt="[Mensaje borrado por WILO IA 🤖]"
            c=load(CH); key="-".join(sorted([yo,con])); c.setdefault(key,[]).append({"de":yo,"txt":txt}); save(CH,c)
            self.redir(f"/chat?yo={yo}&con={con}"); return
        if self.path=="/guardar_puntos":
            nom=d.get("u",[""])[0].lower();
            if self.sesion()!=nom:
                self.send("NO ERES EL DUEÑO"); return
            pts=int(d.get("pts",["0"])[0]); u=load(AU)
            if nom in u:
                u[nom]["puntos"]=u[nom].get("puntos",0)+pts
                u[nom]["nivel"]=1+u[nom]["puntos"]//500
                if u[nom]["puntos"]>=1000:
                    u[nom]["corona"]=True
                    u[nom]["insignia"]="👑 REY WILO"
                save(AU,u)
            self.send("OK"); return

http.server.ThreadingHTTPServer(("0.0.0.0", int(os.environ.get("PORT",8000))), H).serve_forever()
