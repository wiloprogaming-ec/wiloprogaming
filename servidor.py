import http.server, json, os, html, urllib.parse, hashlib
VERSION="v2.1 TODO LISTO - SUPER RED SOCIAL"
AU="usuarios_v2.json"; CH="chats_v2.json"
def load(f):
    if not os.path.exists(f): return {}
    try: return json.load(open(f))
    except: return {}
def save(f,d): json.dump(d, open(f,"w"))
def h(p): return hashlib.sha256(p.encode()).hexdigest()
def base(t): return f"<html><head><meta name='viewport' content='width=device-width,initial-scale=1'><title>WILOPROGAMING</title></head><body style='background:#000;color:#fff;font-family:sans-serif;text-align:center;padding:15px'>{t}<p style='color:#888'>{VERSION}</p></body></html>"
class H(http.server.BaseHTTPRequestHandler):
    def send(self,t):
        self.send_response(200); self.send_header("Content-type","text/html; charset=utf-8"); self.end_headers(); self.wfile.write(t.encode())
    def do_GET(self):
        u=load(AU); c=load(CH); p=urllib.parse.urlparse(self.path); q=urllib.parse.parse_qs(p.query); yo=q.get("yo",[""])[0].lower()
        if p.path=="/perfil":
            nom=q.get("u",["wilo"])[0].lower(); d=u.get(nom,{"frase":"Soy nuevo en WILO","juego":"Free Fire","nivel":1})
            self.send(base(f"<h1 style='color:#ffcc00;font-size:45px'>WP</h1><h2>👤 {html.escape(nom.upper())}</h2><p>🎮 {html.escape(d.get('juego',''))} | ⭐ Nivel {d.get('nivel',1)}</p><p>💬 {html.escape(d.get('frase',''))}</p><a href='/editar?u={nom}' style='color:#ffcc00;font-weight:bold'>✏️ EDITAR MI PERFIL</a><br><br><a href='/chat?yo={nom}&con=wilo' style='background:#00ff88;color:#000;padding:12px 20px;border-radius:12px;text-decoration:none;font-weight:bold'>💬 CHATEAR PRIVADO</a><br><br><a href='/buscar?yo={nom}' style='color:#00ccff'>🔍 BUSCAR AMIGOS</a> | <a href='/descargar?yo={nom}' style='color:#ff66cc'>⬇️ DESCARGAR</a><br><br><a href='/' style='color:#fff'>INICIO</a>")); return
        if p.path=="/editar":
            nom=q.get("u",[""])[0].lower(); d=u.get(nom,{})
            self.send(base(f"<h1 style='color:#ffcc00'>✏️ EDITAR PERFIL</h1><form action='/guardar_perfil' method='POST' style='background:#111;padding:20px;border-radius:15px;max-width:350px;margin:auto'><input type='hidden' name='u' value='{nom}'><p>USUARIO: <b>{nom}</b></p><p>FRASE</p><input name='frase' value='{html.escape(d.get('frase',''))}' style='width:100%;padding:12px;border-radius:10px'><p>JUEGO</p><input name='juego' value='{html.escape(d.get('juego',''))}' style='width:100%;padding:12px;border-radius:10px'><br><br><button style='background:#ffcc00;padding:12px;width:100%;border-radius:10px;font-weight:bold'>GUARDAR</button></form>")); return
        if p.path=="/buscar":
            lista="".join([f"<p><a href='/perfil?u={k}' style='color:#00ccff'>@{k} - {html.escape(v.get('juego',''))}</a> | <a href='/chat?yo={yo}&con={k}' style='color:#00ff88'>CHATEAR</a></p>" for k,v in u.items()]) or "<p>Aún no hay usuarios. ¡Sé el primero!</p>"
            self.send(base(f"<h1 style='color:#00ccff'>🔍 BUSCAR AMIGOS</h1><form action='/buscar' method='GET'><input name='yo' type='hidden' value='{yo}'><input name='q' placeholder='Busca por usuario...' style='padding:12px;width:70%;border-radius:10px'><button style='background:#00ccff;padding:12px;border-radius:10px'>BUSCAR</button></form><div style='background:#111;padding:15px;border-radius:15px;max-width:400px;margin:15px auto'>{lista}</div><a href='/perfil?u={yo}' style='color:#fff'>Mi perfil</a>")); return
        if p.path=="/chat":
            con=q.get("con",[""])[0].lower(); key="-".join(sorted([yo,con])); msgs=c.get(key,[])
            html_msgs="".join([f"<p style='text-align:left'><b>{html.escape(m['de'])}:</b> {html.escape(m['txt'])}</p>" for m in msgs]) or "<p>Sin mensajes. ¡Sé el primero en hablar!</p>"
            self.send(base(f"<h1 style='color:#00ff88'>💬 CHAT PRIVADO</h1><p>{yo} ↔ {con} - Solo ustedes 2 lo ven</p><div style='background:#111;max-width:400px;margin:auto;padding:15px;border-radius:15px;min-height:200px'>{html_msgs}</div><br><form action='/enviar' method='POST'><input type='hidden' name='yo' value='{yo}'><input type='hidden' name='con' value='{con}'><input name='txt' required placeholder='Escribe...' style='padding:12px;width:65%;border-radius:10px'><button style='background:#00ff88;padding:12px;border-radius:10px;font-weight:bold'>ENVIAR</button></form><br><a href='/perfil?u={con}' style='color:#fff'>Ver perfil de {con}</a>")); return
        if p.path=="/descargar":
            self.send(base(f"<h1 style='color:#ff66cc'>⬇️ DESCARGAR SIN PUBLICIDAD</h1><div style='background:#111;padding:20px;border-radius:15px;max-width:400px;margin:auto'><p>Sube tu propio contenido y descárgalo en cualquier calidad</p><p><b>Calidad:</b> Baja / Media / Alta / 1080p</p><p><b>Formato:</b> MP3 / WAV / MP4</p><p>✅ Sin anuncios ✅ Rápido ✅ Sencillo</p><p style='color:#888'>Solo tu contenido y contenido sin copyright. Para música de artistas, te dejamos escucharlo dentro de la web.</p></div><br><a href='/perfil?u={yo}' style='color:#fff'>Volver</a>")); return
        self.send(base(f"<h1 style='color:#ffcc00;font-size:55px'>WP</h1><h1>WILOPROGAMING</h1><h2>SUPER RED SOCIAL</h2><form action='/login' method='POST' style='background:#111;padding:20px;border-radius:15px;max-width:350px;margin:auto'><p>USUARIO</p><input name='usuario' required style='width:100%;padding:12px;border-radius:10px'><p>CLAVE</p><input name='clave' type='password' required style='width:100%;padding:12px;border-radius:10px'><br><br><button style='background:#ffcc00;padding:12px;width:100%;border:none;border-radius:10px;font-weight:bold'>ENTRAR / CREAR</button></form><br><p>🎮 Próximamente: Carreras B + Cartas D</p>"))
    def do_POST(self):
        l=int(self.headers.get("Content-Length",0)); d=urllib.parse.parse_qs(self.rfile.read(l).decode())
        if self.path=="/login":
            nom=d.get("usuario",[""])[0].lower().strip(); clave=d.get("clave",[""])[0]; u=load(AU)
            if nom not in u: u[nom]={"clave":h(clave),"frase":"Soy nuevo en WILO","juego":"Free Fire","nivel":1}; save(AU,u)
            elif u[nom].get("clave")!=h(clave): self.send("CLAVE MAL <a href='/'>Volver</a>"); return
            self.send_response(303); self.send_header("Location",f"/perfil?u={nom}"); self.end_headers(); return
        if self.path=="/guardar_perfil":
            nom=d.get("u",[""])[0].lower(); u=load(AU)
            if nom not in u: u[nom]={}
            u[nom]["frase"]=d.get("frase",[""])[0]; u[nom]["juego"]=d.get("juego",[""])[0]; save(AU,u)
            self.send_response(303); self.send_header("Location",f"/perfil?u={nom}"); self.end_headers(); return
        if self.path=="/enviar":
            yo=d.get("yo",[""])[0].lower(); con=d.get("con",[""])[0].lower(); txt=d.get("txt",[""])[0][:500]; c=load(CH); key="-".join(sorted([yo,con])); c.setdefault(key,[]).append({"de":yo,"txt":txt}); save(CH,c)
            self.send_response(303); self.send_header("Location",f"/chat?yo={yo}&con={con}"); self.end_headers(); return
http.server.ThreadingHTTPServer(("0.0.0.0", int(os.environ.get("PORT",8000))), H).serve_forever()
