import http.server, socketserver, os, base64, urllib.parse, html
os.chdir(os.path.expanduser("~/WILO-WEB"))
os.makedirs("musica", exist_ok=True)
USER="wilo"; PASS="wilo123"
# PRINCIPAL - NO SE TOCA, QUEDA HERMOSA COMO ESTA
CSS="<style>body{background:#0a0a0a;color:white;font-family:sans-serif;text-align:center;margin:0;padding:15px}h1{font-size:36px;background:linear-gradient(90deg,#00ff88,#00ccff);-webkit-background-clip:text;-webkit-text-fill-color:transparent}.nav{display:flex;gap:8px;justify-content:center;flex-wrap:wrap}.nav a{background:#222;color:white;text-decoration:none;padding:10px 14px;border-radius:20px;font-size:14px}.card{background:#1a1a1a;border-radius:20px;padding:18px;margin:14px auto;max-width:430px;border:1px solid #333;text-align:left}.btn{display:block;background:#00ff88;color:black;font-weight:bold;text-decoration:none;padding:14px;border-radius:15px;margin:10px auto;max-width:430px}audio{width:100%;margin-top:10px}input{width:90%;padding:14px;border-radius:12px;border:none;background:#222;color:white;margin:5px 0}button{background:#00ff88;padding:13px 20px;border-radius:12px;font-weight:bold;border:none}.msg{background:#222;padding:11px;border-radius:14px;margin:7px 0;text-align:left}.msg b{color:#00ff88}.small{color:#aaa;font-size:13px}.search{background:#222;border:1px solid #333;color:white;padding:13px;border-radius:15px;width:90%;margin:10px 0}</style>"
NAV="<div class='nav'><a href='/'>🏠 INICIO</a><a href='/musica'>🎵 RADIO</a><a href='/chat'>💬 CHAT</a><a href='/subir'>📤 SUBIR</a><a href='/archivos'>📁 ARCHIVOS</a><a href='/control'>📱 CONTROL</a></div>"
def head(t): return f"<html><head><meta name='viewport' content='width=device-width, initial-scale=1'>{CSS}</head><body><h1>🔥 WILO WEB 🔥</h1>{NAV}"
class H(http.server.SimpleHTTPRequestHandler):
    def check(self):
        auth=self.headers.get('Authorization')
        if not auth: return False
        try:
            u,p=base64.b64decode(auth.split()[1]).decode().split(":")
            return u==USER and p==PASS
        except: return False
    def do_GET(self):
        if not self.check():
            self.send_response(401); self.send_header('WWW-Authenticate','Basic realm="WILO"'); self.end_headers(); self.wfile.write(b"Pon clave WILO"); return
        # PRINCIPAL - IGUALITA, NO SE TOCA
        if self.path=="/":
            self.send_response(200); self.send_header("Content-type","text/html; charset=utf-8"); self.end_headers()
            self.wfile.write((head("WILO")+f"<p class='small'>Tu nube mundial - Quito 2026</p><div class='card'><h2>🎵 TU MUNDO WILO</h2><p>Musica, chat, archivos, todo en un lugar.</p></div><a class='btn' href='/musica'>▶️ MI RADIO</a><a class='btn' style='background:#00ccff' href='/chat'>💬 CHAT REAL</a><a class='btn' style='background:#ffcc00' href='/subir'>📤 SUBIR ARCHIVO</a><a class='btn' style='background:#ff55aa;color:white' href='/archivos'>📁 VER ARCHIVOS</a></body></html>").encode()); return
        # RADIO / MUSICA - MEJORADA
        if self.path in ["/musica","/musica/"]:
            files=sorted([f for f in os.listdir("musica") if f.lower().endswith(".mp3")])
            h=head("RADIO")+f"<h2>🎵 MI RADIO WILO</h2><p class='small'>{len(files)} canciones - Toca PLAY y suena</p><input class='search' id='b' placeholder='🔍 Buscar cancion...' onkeyup=\"let v=this.value.toLowerCase();document.querySelectorAll('.song').forEach(s=>s.style.display=s.innerText.toLowerCase().includes(v)?'block':'none')\">"
            for i,f in enumerate(files):
                url="/musica/"+urllib.parse.quote(f)
                h+=f"<div class='card song'><div style='display:flex;gap:10px;align-items:center'><div style='background:linear-gradient(135deg,#00ff88,#00ccff);width:50px;height:50px;border-radius:12px;display:flex;align-items:center;justify-content:center;font-size:22px'>🎵</div><div><b>{html.escape(f[:55])}</b><br><span class='small'>Cancion {i+1} - WILO RADIO</span></div></div><audio controls src='{url}' preload='none' style='margin-top:12px'></audio><a href='{url}' download style='color:#00ff88;font-size:14px'>⬇️ Descargar</a></div>"
            if not files: h+="<div class='card'>No hay musica aun, Wilo. Sube en SUBIR.</div>"
            h+="</body></html>"; self.send_response(200); self.send_header("Content-type","text/html; charset=utf-8"); self.end_headers(); self.wfile.write(h.encode()); return
        # CHAT - MEJORADO
        if self.path in ["/chat","/chat.html"]:
            msgs=""
            if os.path.exists("chat.txt"):
                for line in open("chat.txt",encoding="utf-8",errors="ignore").read().strip().split("\n")[-40:]:
                    if line.strip(): msgs+=f"<div class='msg'><b>WILO 👉</b> {html.escape(line)}</div>"
            h=head("CHAT")+f"<h2>💬 CHAT WILO</h2><p class='small'>Chat real, se guarda todo</p><div class='card'><form method='POST' action='/chat'><input name='m' placeholder='Escribe algo, Wilo...' required><br><button>💬 ENVIAR</button></form></div><div class='card'><h3>💬 Conversacion</h3>{msgs if msgs else '<p class=small>Aun no hay mensajes. Se el primero, Wilo.</p>'}</div><a class='btn' style='background:#00ccff' href='/chat'>🔄 Actualizar</a></body></html>"
            self.send_response(200); self.send_header("Content-type","text/html; charset=utf-8"); self.end_headers(); self.wfile.write(h.encode()); return
        # SUBIR - MEJORADO
        if self.path in ["/subir","/subir/"]:
            h=head("SUBIR")+f"<h2>📤 SUBIR A WILO WEB</h2><div class='card' style='text-align:center'><div style='font-size:50px'>📤</div><h3>Sube tu archivo</h3><p class='small'>Musica, fotos, videos, lo que quieras. Se guarda en tu servidor.</p><form method='POST' action='/subir' enctype='multipart/form-data'><input type='file' name='f' required style='background:#222;padding:15px'><br><br><button style='width:100%;font-size:16px'>🚀 SUBIR AHORA</button></form></div><div class='card'><b>Tips WILO:</b><br><span class='small'>• Si subes MP3, aparece en RADIO<br>• Si subes foto/video, aparece en ARCHIVOS<br>• Maximo sin limite, es tu servidor</span></div></body></html>"
            self.send_response(200); self.send_header("Content-type","text/html; charset=utf-8"); self.end_headers(); self.wfile.write(h.encode()); return
        if self.path in ["/archivos","/archivos/"]:
            files=sorted([f for f in os.listdir(".") if os.path.isfile(f) and not f.startswith(".") and f not in ["servidor.py","chat.txt"]])
            h=head("ARCHIVOS")+f"<h2>📁 ARCHIVOS</h2>"
            for f in files: h+=f"<div class='card'>📄 {html.escape(f)}<br><a href='/{urllib.parse.quote(f)}' download style='color:#00ff88'>⬇️ Descargar</a></div>"
            h+="</body></html>"; self.send_response(200); self.send_header("Content-type","text/html; charset=utf-8"); self.end_headers(); self.wfile.write(h.encode()); return

        # CONTROL WILO - SOLO TUS SCRIPTS, SOLO CON TU CLAVE
        if self.path in ["/control","/control/"]:
            self.send_response(200); self.send_header("Content-type","text/html; charset=utf-8"); self.end_headers()
            h = head("CONTROL")+f"<h2>📱 CONTROL WILO</h2><p class='small'>Solo para TUS celulares o con permiso del dueño. Elige y dale clic.</p><div class='card'><h3>📱 Celulares conectados</h3><p class='small'>Si no sale ninguno, conecta con adb connect primero en Termux.</p><a class='btn' style='background:#00ccff' href='/api/devices'>🔄 Ver celulares conectados</a></div><div class='card'><h3>🤖 Configurar con 1 clic</h3><p class='small'>Solo AUTO TODO, Wilo. Hace todo solo.</p><p class='small'>Toca el botón y espera 20 segundos sin desconectar.</p><a class='btn' style='background:#ffcc00' href='/api/run?script=auto-todo.sh'>🤖 AUTO TODO - Hace todo solo</a></div><div class='card'><p class='small'>✅ Lo que hace TODO EN UNO: Velocidad, densidad 340, anti-espia, bateria.<br>✅ Lo que hace ANTI ESPIA: Bloquea portapapeles / sensores a Facebook, TikTok, Instagram, WhatsApp, YouTube.</p></div></body></html>"
            self.wfile.write(h.encode()); return
        if self.path=="/api/devices":
            import subprocess as sp
            try:
                r=sp.run("adb devices", shell=True, capture_output=True, text=True, timeout=8)
                out=r.stdout+r.stderr
            except Exception as e: out=str(e)
            self.send_response(200); self.send_header("Content-type","text/html; charset=utf-8"); self.end_headers()
            self.wfile.write((head("DEVICES")+f"<div class='card'><h3>📱 Dispositivos</h3><pre style='color:#00ff88;white-space:pre-wrap'>{html.escape(out)}</pre></div><a class='btn' href='/control'>Volver a CONTROL</a></body></html>").encode()); return
        if self.path.startswith("/api/run"):
            import subprocess as sp, urllib.parse as up
            q=up.urlparse(self.path).query
            script=up.parse_qs(q).get("script",[""])[0]
            # SOLO estos 2 scripts, nada más. Seguridad WILO.
            if script not in ["todo-en-uno.sh","anti-espia.sh","auto-todo.sh"]:
                self.send_response(403); self.end_headers(); self.wfile.write(b"Script no permitido"); return
            ruta=os.path.expanduser(f"~/scripts-wilo/{script}")
            try:
                r=sp.run(f"bash {ruta}", shell=True, capture_output=True, text=True, timeout=60)
                out=(r.stdout+r.stderr)[-3000:]
            except Exception as e: out=str(e)
            self.send_response(200); self.send_header("Content-type","text/html; charset=utf-8"); self.end_headers()
            self.wfile.write((head("OK")+f"<div class='card' style='text-align:center'><div style='font-size:50px'>✅</div><h2>LISTO WILO!</h2><p>Se ejecutó {html.escape(script)}</p></div><div class='card'><pre style='color:#00ff88;white-space:pre-wrap'>{html.escape(out)}</pre></div><a class='btn' href='/control'>Volver a CONTROL</a></body></html>").encode()); return
        return super().do_GET()
    def do_POST(self):
        if not self.check():
            self.send_response(401); self.end_headers(); return
        if self.path=="/chat":
            import urllib.parse as up2
            ln=int(self.headers.get('Content-Length',0) or 0)
            body=self.rfile.read(ln).decode(errors='ignore')
            m=up2.parse_qs(body).get('m',[''])[0].strip()[:300]
            if m: open("chat.txt","a",encoding="utf-8").write(m+"\n")
            self.send_response(303); self.send_header("Location","/chat"); self.end_headers(); return
        if self.path=="/subir":
            import re
            ln=int(self.headers.get('Content-Length',0) or 0)
            data=self.rfile.read(ln)
            # Busca el nombre del archivo y el contenido
            m=re.search(rb'filename="([^"]+)"', data)
            if m:
                fn=os.path.basename(m.group(1).decode(errors='ignore'))
                # El contenido viene después de doble salto de linea
                parts=data.split(b'\r\n\r\n',1)
                if len(parts)>1:
                    content=parts[1].rsplit(b'\r\n--',1)[0]
                    open(fn,'wb').write(content)
            self.send_response(200); self.send_header("Content-type","text/html; charset=utf-8"); self.end_headers(); self.wfile.write((head("OK")+f"<div class='card' style='text-align:center'><div style='font-size:50px'>✅</div><h2>SUBIDO WILO!</h2><p>Ya quedo guardado.</p></div><a class='btn' href='/archivos'>Ver archivos</a><a class='btn' style='background:#00ccff' href='/'>Volver</a></body></html>").encode()); return
PORT=8888
socketserver.ThreadingTCPServer.allow_reuse_address=True
socketserver.ThreadingTCPServer(("0.0.0.0",PORT),H).serve_forever()
