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
def base(t, yo=""):
    menu=f"<p><a href='/perfil?u={yo}' style='color:#fff'>Mi Perfil</a> | <a href='/buscar?yo={yo}' style='color:#00ccff'>Buscar</a> | <a href='/candy?yo={yo}' style='color:#ff66cc'>🍬 WILO CANDY</a> | <a href='/descargar?yo={yo}' style='color:#ffcc00'>⬇️ Descargar</a> | <a href='/ranking?yo={yo}' style='color:#00ff88'>🏆 Ranking</a></p>" if yo else ""
    return f"<html><head><meta name='viewport' content='width=device-width,initial-scale=1'><title>WILOPROGAMING</title></head><body style='background:#0a0a0a;color:#fff;font-family:sans-serif;text-align:center;padding:15px'>{menu}{t}<p style='color:#888;font-size:12px'>{VERSION}</p></body></html>"
def es_verificado(u, nom):
    d=u.get(nom,{})
    return d.get("verificado", False) or nom=="wilo"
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
        if p.path=="/descargar":
            self.send(base(f"<h1 style='color:#ffcc00'>⬇️ DESCARGAR POR URL</h1><p>Pega la URL de TU archivo y descárgalo sin publicidad</p><form action='/bajar' method='GET' style='background:#111;padding:20px;border-radius:15px;max-width:400px;margin:auto'><input type='hidden' name='yo' value='{yo}'><p>URL DEL ARCHIVO</p><input name='url' required placeholder='https://ejemplo.com/mi-video.mp4' style='width:100%;padding:12px;border-radius:10px'><br><br><button style='background:#ffcc00;padding:12px;width:100%;border-radius:10px;font-weight:bold'>⬇️ DESCARGAR AHORA</button></form><br><div style='background:#111;padding:15px;border-radius:15px;max-width:400px;margin:auto;text-align:left'><p>✅ Funciona con: MP4, MP3, JPG, PNG, PDF, ZIP</p><p>✅ Sin anuncios</p><p>⚠️ Solo tu contenido o contenido sin copyright</p></div>", yo)); return
        if p.path=="/perfil":
            nom=q.get("u",["wilo"])[0].lower(); d=u.get(nom,{"frase":"Soy nuevo en WILO","juego":"Free Fire","nivel":1,"puntos":0,"avatar":"😎"})
            ver="✅ VERIFICADO WILO PRO 👑" if es_verificado(u,nom) else f"<a href='/pedir_verificacion?u={nom}' style='color:#00ccff'>Solicitar verificación (Necesitas 500 puntos)</a>"
            ia=ia_consejo(u,nom)
            extra=""
            if yo=="wilo" and nom!="wilo":
                extra=f"<br><a href='/verificar?admin=wilo&u={nom}' style='background:#ffcc00;color:#000;padding:10px;border-radius:10px;text-decoration:none;font-weight:bold'>✅ VERIFICAR A {nom}</a>"
            self.send(base(f"<h1 style='color:#ffcc00;font-size:45px'>{html.escape(d.get('avatar','😎'))}</h1><h2>{nombre_html(u,nom)}</h2><p>{ver}</p><p>🎮 {html.escape(d.get('juego',''))} | ⭐ Nivel {d.get('nivel',1)} | 🍬 Puntos: {d.get('puntos',0)}</p><p>💬 {html.escape(d.get('frase',''))}</p><div style='background:#1a1a2e;padding:12px;border-radius:12px;max-width:400px;margin:10px auto'><b>🤖 WILO IA:</b><br>{ia}</div>{extra}<br><a href='/editar?u={nom}' style='color:#ffcc00;font-weight:bold'>✏️ EDITAR MI PERFIL</a><br><br><a href='/chat?yo={nom}&con=wilo' style='background:#00ff88;color:#000;padding:12px 20px;border-radius:12px;text-decoration:none;font-weight:bold'>💬 CHATEAR PRIVADO</a><br><br><a href='/candy?yo={nom}' style='background:#ff66cc;color:#fff;padding:14px 22px;border-radius:12px;text-decoration:none;font-weight:bold'>🍬 JUGAR WILO CANDY</a>", yo if yo else nom)); return
        if p.path=="/editar":
            nom=q.get("u",[""])[0].lower(); d=u.get(nom,{})
            opts="".join([f"<label style='display:inline-block;margin:5px;background:#222;padding:10px;border-radius:10px'><input type='radio' name='avatar' value='{a}'> <span style='font-size:28px'>{a}</span></label>" for a in AVATARES])
            self.send(base(f"<h1 style='color:#ffcc00'>✏️ EDITAR PERFIL</h1><form action='/guardar_perfil' method='POST' style='background:#111;padding:20px;border-radius:15px;max-width:380px;margin:auto'><input type='hidden' name='u' value='{nom}'><p>ELIGE TU AVATAR</p>{opts}<p>FRASE</p><input name='frase' value='{html.escape(d.get('frase',''))}' style='width:100%;padding:12px;border-radius:10px'><p>JUEGO</p><input name='juego' value='{html.escape(d.get('juego',''))}' style='width:100%;padding:12px;border-radius:10px'><br><br><button style='background:#ffcc00;padding:12px;width:100%;border-radius:10px;font-weight:bold'>GUARDAR</button></form>", nom)); return
        if p.path=="/buscar":
            def orden(x):
                v=x[1]; return (-(1 if es_verificado(u,x[0]) else 0), -v.get("puntos",0))
            lista="".join([f"<p>{nombre_html(u,k)} - {html.escape(v.get('juego',''))} | {v.get('puntos',0)} pts | <a href='/perfil?u={k}' style='color:#00ccff'>Ver</a> | <a href='/chat?yo={yo}&con={k}' style='color:#00ff88'>Chatear</a></p>" for k,v in sorted(u.items(), key=orden)]) or "<p>Aún no hay usuarios.</p>"
            self.send(base(f"<h1 style='color:#00ccff'>🔍 BUSCAR AMIGOS</h1><p>Los verificados ✅ salen primero</p><div style='background:#111;padding:15px;border-radius:15px;max-width:420px;margin:15px auto'>{lista}</div>", yo)); return
        if p.path=="/ranking":
            rank=sorted(u.items(), key=lambda x: -x[1].get("puntos",0))[:10]
            html_r="".join([f"<p>#{i+1} {nombre_html(u,k)} - {v.get('puntos',0)} pts - Nivel {v.get('nivel',1)}</p>" for i,(k,v) in enumerate(rank)]) or "<p>Sin puntos aún. Juega WILO CANDY.</p>"
            self.send(base(f"<h1 style='color:#ffcc00'>🏆 RANKING WILO</h1><div style='background:#111;padding:15px;border-radius:15px;max-width:420px;margin:auto'>{html_r}</div>", yo)); return
        if p.path=="/chat":
            con=q.get("con",[""])[0].lower(); key="-".join(sorted([yo,con])); msgs=c.get(key,[])
            def fmt(m):
                col="#ffcc00" if es_verificado(u,m['de']) else "#fff"
                return f"<p style='text-align:left'><b style='color:{col}'>{html.escape(m['de'])} {'✅' if es_verificado(u,m['de']) else ''}:</b> {html.escape(m['txt'])}</p>"
            html_msgs="".join([fmt(m) for m in msgs]) or "<p>Sin mensajes. ¡Sé el primero!</p>"
            self.send(base(f"<h1 style='color:#00ff88'>💬 CHAT PRIVADO</h1><p>{yo} ↔ {con}</p><div style='background:#111;max-width:400px;margin:auto;padding:15px;border-radius:15px;min-height:180px'>{html_msgs}</div><br><form action='/enviar' method='POST'><input type='hidden' name='yo' value='{yo}'><input type='hidden' name='con' value='{con}'><input name='txt' required placeholder='Escribe...' style='padding:12px;width:65%;border-radius:10px'><button style='background:#00ff88;padding:12px;border-radius:10px;font-weight:bold'>ENVIAR</button></form>", yo)); return
        if p.path=="/verificar":
            admin=q.get("admin",[""])[0].lower(); nom=q.get("u",[""])[0].lower()
            if admin=="wilo" and nom in u:
                u[nom]["verificado"]=True; save(AU,u)
                self.send(base(f"<h1>✅ {nom} AHORA ES VERIFICADO</h1><a href='/perfil?u={nom}' style='color:#fff'>Ver perfil</a>", "wilo")); return
            self.send(base("<h2>Solo Wilo puede verificar</h2>", yo)); return
        if p.path=="/pedir_verificacion":
            nom=q.get("u",[""])[0].lower(); d=u.get(nom,{})
            if d.get("puntos",0)>=500:
                self.send(base(f"<h1>✅ SOLICITUD ENVIADA</h1><p>{nom}, tienes {d.get('puntos',0)} puntos. Wilo te verificará pronto.</p>", nom))
            else:
                self.send(base(f"<h1>Te faltan puntos</h1><p>Necesitas 500 puntos. Tienes {d.get('puntos',0)}. Juega WILO CANDY.</p><a href='/candy?yo={nom}' style='color:#ff66cc'>Jugar Candy</a>", nom))
            return
        self.send(base(f"<h1 style='color:#ffcc00;font-size:55px'>WP</h1><h1>WILOPROGAMING</h1><h2>SUPER RED SOCIAL + WILO CANDY</h2><form action='/login' method='POST' style='background:#111;padding:20px;border-radius:15px;max-width:350px;margin:auto'><p>USUARIO</p><input name='usuario' required style='width:100%;padding:12px;border-radius:10px'><p>CLAVE</p><input name='clave' type='password' required style='width:100%;padding:12px;border-radius:10px'><br><br><button style='background:#ffcc00;padding:12px;width:100%;border:none;border-radius:10px;font-weight:bold'>ENTRAR / CREAR</button></form><br><p>🍬 WILO CANDY Original | ✅ Verificados | 🤖 WILO IA | ⬇️ Descargar por URL</p>"))
    def do_POST(self):
        l=int(self.headers.get("Content-Length",0)); d=urllib.parse.parse_qs(self.rfile.read(l).decode())
        if self.path=="/login":
            nom=d.get("usuario",[""])[0].lower().strip(); clave=d.get("clave",[""])[0]; u=load(AU)
            if nom not in u: u[nom]={"clave":h(clave),"frase":"Soy nuevo en WILO","juego":"Free Fire","nivel":1,"puntos":0,"avatar":"😎","verificado": nom=="wilo"}; save(AU,u)
            elif u[nom].get("clave")!=h(clave): self.send(base("<h1 style='color:#ff4444;font-size:50px'>CLAVE MAL</h1><p>Esa clave no es, WILO</p><a href='/' style='background:#ffcc00;color:#000;padding:14px 30px;border-radius:12px;text-decoration:none;font-weight:bold'>VOLVER A INTENTAR</a>")); return
            self.redir(f"/perfil?u={nom}"); return
        if self.path=="/guardar_perfil":
            nom=d.get("u",[""])[0].lower(); u=load(AU)
            if nom not in u: u[nom]={}
            u[nom]["frase"]=d.get("frase",[""])[0]; u[nom]["juego"]=d.get("juego",[""])[0]; u[nom]["avatar"]=d.get("avatar",["😎"])[0]; save(AU,u)
            self.redir(f"/perfil?u={nom}"); return
        if self.path=="/enviar":
            yo=d.get("yo",[""])[0].lower(); con=d.get("con",[""])[0].lower(); txt=d.get("txt",[""])[0][:500]
            malas=["puta","mierda","pendejo","verga","cabron"]
            for m in malas:
                if m in txt.lower(): txt="[Mensaje borrado por WILO IA 🤖]"
            c=load(CH); key="-".join(sorted([yo,con])); c.setdefault(key,[]).append({"de":yo,"txt":txt}); save(CH,c)
            self.redir(f"/chat?yo={yo}&con={con}"); return
        if self.path=="/guardar_puntos":
            nom=d.get("u",[""])[0].lower(); pts=int(d.get("pts",["0"])[0]); u=load(AU)
            if nom in u:
                u[nom]["puntos"]=u[nom].get("puntos",0)+pts
                u[nom]["nivel"]=1+u[nom]["puntos"]//500
                save(AU,u)
            self.send("OK"); return
            opts="".join([f"<label style='display:inline-block;margin:5px;background:#222;padding:10px;border-radius:10px'><input type='radio' name='avatar' value='{a}'> <span style='font-size:28px'>{a}</span></label>" for a in AVATARES])
            self.send(base(f"<h1 style='color:#ffcc00'>✏️ EDITAR PERFIL</h1><form action='/guardar_perfil' method='POST' style='background:#111;padding:20px;border-radius:15px;max-width:380px;margin:auto'><input type='hidden' name='u' value='{nom}'><p>ELIGE TU AVATAR</p>{opts}<p>FRASE</p><input name='frase' value='{html.escape(d.get('frase',''))}' style='width:100%;padding:12px;border-radius:10px'><p>JUEGO</p><input name='juego' value='{html.escape(d.get('juego',''))}' style='width:100%;padding:12px;border-radius:10px'><br><br><button style='background:#ffcc00;padding:12px;width:100%;border-radius:10px;font-weight:bold'>GUARDAR</button></form>", nom)); return
        if p.path=="/buscar":
            def orden(x):
                v=x[1]; return (-(1 if es_verificado(u,x[0]) else 0), -v.get("puntos",0))
            lista="".join([f"<p>{nombre_html(u,k)} - {html.escape(v.get('juego',''))} | {v.get('puntos',0)} pts | <a href='/perfil?u={k}' style='color:#00ccff'>Ver</a> | <a href='/chat?yo={yo}&con={k}' style='color:#00ff88'>Chatear</a></p>" for k,v in sorted(u.items(), key=orden)]) or "<p>Aún no hay usuarios.</p>"
            self.send(base(f"<h1 style='color:#00ccff'>🔍 BUSCAR AMIGOS</h1><p>Los verificados ✅ salen primero</p><div style='background:#111;padding:15px;border-radius:15px;max-width:420px;margin:15px auto'>{lista}</div>", yo)); return
        if p.path=="/ranking":
            rank=sorted(u.items(), key=lambda x: -x[1].get("puntos",0))[:10]
            html_r="".join([f"<p>#{i+1} {nombre_html(u,k)} - {v.get('puntos',0)} pts - Nivel {v.get('nivel',1)}</p>" for i,(k,v) in enumerate(rank)]) or "<p>Sin puntos aún. Juega WILO CANDY.</p>"
            self.send(base(f"<h1 style='color:#ffcc00'>🏆 RANKING WILO</h1><div style='background:#111;padding:15px;border-radius:15px;max-width:420px;margin:auto'>{html_r}</div>", yo)); return
        if p.path=="/chat":
            con=q.get("con",[""])[0].lower(); key="-".join(sorted([yo,con])); msgs=c.get(key,[])
            def fmt(m):
                col="#ffcc00" if es_verificado(u,m['de']) else "#fff"
                return f"<p style='text-align:left'><b style='color:{col}'>{html.escape(m['de'])} {'✅' if es_verificado(u,m['de']) else ''}:</b> {html.escape(m['txt'])}</p>"
            html_msgs="".join([fmt(m) for m in msgs]) or "<p>Sin mensajes. ¡Sé el primero!</p>"
            self.send(base(f"<h1 style='color:#00ff88'>💬 CHAT PRIVADO</h1><p>{yo} ↔ {con}</p><div style='background:#111;max-width:400px;margin:auto;padding:15px;border-radius:15px;min-height:180px'>{html_msgs}</div><br><form action='/enviar' method='POST'><input type='hidden' name='yo' value='{yo}'><input type='hidden' name='con' value='{con}'><input name='txt' required placeholder='Escribe...' style='padding:12px;width:65%;border-radius:10px'><button style='background:#00ff88;padding:12px;border-radius:10px;font-weight:bold'>ENVIAR</button></form>", yo)); return
        if p.path=="/verificar":
            admin=q.get("admin",[""])[0].lower(); nom=q.get("u",[""])[0].lower()
            if admin=="wilo" and nom in u:
                u[nom]["verificado"]=True; save(AU,u)
                self.send(base(f"<h1>✅ {nom} AHORA ES VERIFICADO</h1><a href='/perfil?u={nom}' style='color:#fff'>Ver perfil</a>", "wilo")); return
            self.send(base("<h2>Solo Wilo puede verificar</h2>", yo)); return
        if p.path=="/pedir_verificacion":
            nom=q.get("u",[""])[0].lower(); d=u.get(nom,{})
            if d.get("puntos",0)>=500:
                self.send(base(f"<h1>✅ SOLICITUD ENVIADA</h1><p>{nom}, tienes {d.get('puntos',0)} puntos. Wilo te verificará pronto.</p>", nom))
            else:
                self.send(base(f"<h1>Te faltan puntos</h1><p>Necesitas 500 puntos. Tienes {d.get('puntos',0)}. Juega WILO CANDY.</p><a href='/candy?yo={nom}' style='color:#ff66cc'>Jugar Candy</a>", nom))
            return
        if p.path=="/candy":
            html_candy=open("candy.html").read().replace("YO", yo)
            self.send(base(html_candy, yo)); return
        self.send(base(f"<h1 style='color:#ffcc00;font-size:55px'>WP</h1><h1>WILOPROGAMING</h1><h2>SUPER RED SOCIAL + WILO CANDY</h2><form action='/login' method='POST' style='background:#111;padding:20px;border-radius:15px;max-width:350px;margin:auto'><p>USUARIO</p><input name='usuario' required style='width:100%;padding:12px;border-radius:10px'><p>CLAVE</p><input name='clave' type='password' required style='width:100%;padding:12px;border-radius:10px'><br><br><button style='background:#ffcc00;padding:12px;width:100%;border:none;border-radius:10px;font-weight:bold'>ENTRAR / CREAR</button></form><br><p>🍬 WILO CANDY Original | ✅ Verificados | 🤖 WILO IA | ⬇️ Descargar por URL</p>"))
    def do_POST(self):
        l=int(self.headers.get("Content-Length",0)); d=urllib.parse.parse_qs(self.rfile.read(l).decode())
        if self.path=="/login":
            nom=d.get("usuario",[""])[0].lower().strip(); clave=d.get("clave",[""])[0]; u=load(AU)
            if nom not in u: u[nom]={"clave":h(clave),"frase":"Soy nuevo en WILO","juego":"Free Fire","nivel":1,"puntos":0,"avatar":"😎","verificado": nom=="wilo"}; save(AU,u)
            elif u[nom].get("clave")!=h(clave): self.send(base("<h1 style='color:#ff4444;font-size:50px'>CLAVE MAL</h1><p>Esa clave no es, WILO</p><a href='/' style='background:#ffcc00;color:#000;padding:14px 30px;border-radius:12px;text-decoration:none;font-weight:bold'>VOLVER A INTENTAR</a>")); return
            self.redir(f"/perfil?u={nom}"); return
        if self.path=="/guardar_perfil":
            nom=d.get("u",[""])[0].lower(); u=load(AU)
            if nom not in u: u[nom]={}
            u[nom]["frase"]=d.get("frase",[""])[0]; u[nom]["juego"]=d.get("juego",[""])[0]; u[nom]["avatar"]=d.get("avatar",["😎"])[0]; save(AU,u)
            self.redir(f"/perfil?u={nom}"); return
        if self.path=="/enviar":
            yo=d.get("yo",[""])[0].lower(); con=d.get("con",[""])[0].lower(); txt=d.get("txt",[""])[0][:500]
            malas=["puta","mierda","pendejo","verga","cabron"]
            for m in malas:
                if m in txt.lower(): txt="[Mensaje borrado por WILO IA 🤖]"
            c=load(CH); key="-".join(sorted([yo,con])); c.setdefault(key,[]).append({"de":yo,"txt":txt}); save(CH,c)
            self.redir(f"/chat?yo={yo}&con={con}"); return
        if self.path=="/guardar_puntos":
            nom=d.get("u",[""])[0].lower(); pts=int(d.get("pts",["0"])[0]); u=load(AU)
            if nom in u:
                u[nom]["puntos"]=u[nom].get("puntos",0)+pts
                u[nom]["nivel"]=1+u[nom]["puntos"]//500
                save(AU,u)
            self.send("OK"); return

http.server.ThreadingHTTPServer(("0.0.0.0", int(os.environ.get("PORT",8000))), H).serve_forever()
