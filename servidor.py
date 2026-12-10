import http.server, json, os, html, urllib.parse, hashlib
VERSION="v2.0 MODO DIOS - SUPER RED SOCIAL"
ARCH="usuarios_v2.json"
def cargar():
    if not os.path.exists(ARCH): return {}
    try: return json.load(open(ARCH))
    except: return {}
def guardar(d): json.dump(d, open(ARCH,"w"))
def h(pw): return hashlib.sha256(pw.encode()).hexdigest()
class H(http.server.BaseHTTPRequestHandler):
    def send(self, t):
        self.send_response(200); self.send_header("Content-type","text/html; charset=utf-8"); self.end_headers(); self.wfile.write(t.encode())
    def do_GET(self):
        u=cargar()
        if self.path.startswith("/perfil"):
            q=urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
            nom=q.get("u",["wilo"])[0].lower()
            d=u.get(nom, {"frase":"Soy nuevo en WILO","juego":"Free Fire","nivel":1})
            self.send(f"<html><body style='background:#000;color:#fff;font-family:sans-serif;text-align:center'><h1 style='color:#ffcc00'>WILOPROGAMING {VERSION}</h1><h2>👤 {html.escape(nom.upper())}</h2><p>{html.escape(d.get('frase',''))}</p><p>🎮 {html.escape(d.get('juego',''))} | ⭐ Nivel {d.get('nivel',1)}</p><a href='/chat?u={nom}' style='color:#00ff88'>💬 CHATEAR PRIVADO</a> | <a href='/' style='color:#fff'>INICIO</a></body></html>"); return
        if self.path.startswith("/chat"):
            q=urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
            nom=q.get("u",["wilo"])[0]
            self.send(f"<html><body style='background:#000;color:#fff;font-family:sans-serif;text-align:center'><h1 style='color:#ffcc00'>💬 CHAT PRIVADO - {html.escape(nom)}</h1><p>Solo tú y tu amigo ven esto. Seguro y privado.</p><div id='c' style='background:#111;max-width:400px;margin:auto;padding:15px;border-radius:15px;min-height:200px'></div><br><input id='m' placeholder='Escribe...' style='padding:12px;width:70%;border-radius:10px'><button onclick=\"document.getElementById('c').innerHTML+='<p>Yo: '+document.getElementById('m').value+'</p>';document.getElementById('m').value=''\" style='background:#ffcc00;padding:12px;border-radius:10px;font-weight:bold'>ENVIAR</button><br><br><a href='/perfil?u={nom}' style='color:#fff'>Volver al perfil</a><p>{VERSION}</p></body></html>"); return
        self.send(f"<html><body style='background:#000;color:#fff;font-family:sans-serif;text-align:center;padding:20px'><h1 style='color:#ffcc00;font-size:50px'>WP</h1><h1>WILOPROGAMING</h1><p>{VERSION}</p><h2>SUPER RED SOCIAL</h2><form action='/login' method='POST' style='background:#111;padding:20px;border-radius:15px;max-width:350px;margin:auto'><p>USUARIO</p><input name='usuario' required style='width:100%;padding:12px;border-radius:10px'><p>CLAVE</p><input name='clave' type='password' required style='width:100%;padding:12px;border-radius:10px'><br><br><button style='background:#ffcc00;padding:12px;width:100%;border:none;border-radius:10px;font-weight:bold'>ENTRAR / CREAR</button></form><br><a href='/perfil?u=wilo' style='color:#00ccff'>Ver perfil de WILO</a><br><br><p>🎮 Próximamente: Carreras B + Cartas D</p></body></html>")
    def do_POST(self):
        l=int(self.headers.get("Content-Length",0)); data=urllib.parse.parse_qs(self.rfile.read(l).decode())
        nom=data.get("usuario",[""])[0].lower().strip(); clave=data.get("clave",[""])[0]
        u=cargar()
        if nom not in u: u[nom]={"clave":h(clave),"frase":"Soy nuevo en WILO","juego":"Free Fire","nivel":1}; guardar(u)
        elif u[nom].get("clave")!=h(clave):
            self.send("<h1>CLAVE MAL</h1><a href='/'>Volver</a>"); return
        self.send_response(303); self.send_header("Location",f"/perfil?u={nom}"); self.end_headers()
http.server.ThreadingHTTPServer(("0.0.0.0", int(os.environ.get("PORT",8000))), H).serve_forever()
