import os, json, hashlib, urllib.parse, base64, re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from http.cookies import SimpleCookie

BASE="."
USERS="usuarios.json"; POSTS="posts.json"; MSGS="mensajes.json"
def load(f, d):
    try: return json.load(open(f))
    except: return d
def save(f, d): json.dump(d, open(f,"w"))
def h(p): return hashlib.sha256(p.encode()).hexdigest()
def get_user(cookies):
    c=SimpleCookie(cookies or ""); 
    if "u" not in c: return None
    u=load(USERS,{})
    return u.get(c["u"].value)

class H(BaseHTTPRequestHandler):
    def log_message(self,*a): pass
    def send_html(self, html, code=200, cookie=None):
        self.send_response(code); self.send_header("Content-Type","text/html; charset=utf-8")
        if cookie: self.send_header("Set-Cookie", cookie)
        self.end_headers(); self.wfile.write(html.encode())
    def nav(self, u):
        name = u['nombre'] if u else "Invitado"
        foto = f"<img src='/{u['foto']}' style='width:32px;height:32px;border-radius:50%;object-fit:cover;vertical-align:middle'>" if u and u.get('foto') else "👤"
        ver = " ✅" if u and u.get('verificado') else ""
        corona = " 👑" if u and u.get('user')=="wilo" else ""
        return f"""<div style='background:#111;color:#fff;padding:12px;text-align:center;position:sticky;top:0;z-index:99'>
        <b style='font-size:22px;color:#ffcc00'>🔥 WILOPROGAMING 🔥</b><br>
        <a href='/' style='color:#fff'>🏠 MURO</a> | <a href='/chat' style='color:#fff'>💬 CHAT GENERAL</a> | <a href='/usuarios' style='color:#fff'>👥 USUARIOS</a> | <a href='/perfil' style='color:#fff'>{foto} {name}{ver}{corona}</a> | <a href='/logout' style='color:#ff5555'>Salir</a></div>"""
    def do_GET(self):
        u=get_user(self.headers.get('Cookie'))
        path=urllib.parse.urlparse(self.path).path
        # Archivos fotos/videos
        if path.startswith("/file/"):
            fn=path[6:]; p=os.path.join(BASE,fn)
            if os.path.exists(p):
                ext=fn.split('.')[-1].lower()
                ct="image/jpeg" if ext in ["jpg","jpeg","png"] else "video/mp4" if ext=="mp4" else "application/octet-stream"
                self.send_response(200); self.send_header("Content-Type",ct); self.end_headers(); self.wfile.write(open(p,'rb').read()); return
        if path=="/logout":
            self.send_html("<script>location.href='/login'</script>", cookie="u=; Path=/; Max-Age=0"); return
        if not u and path not in ["/login","/registro"]:
            self.send_response(302); self.send_header("Location","/login"); self.end_headers(); return
        if path=="/login":
            self.send_html(f"<body style='background:#000;color:#fff;text-align:center;font-family:sans-serif'><h1>🔥 WILOPROGAMING 🔥</h1><h2>Entrar</h2><form method='POST' action='/login'><input name='user' placeholder='Usuario' required><br><br><input type='password' name='pass' placeholder='Clave' required><br><br><button style='background:#ffcc00;padding:12px 30px;border:none;border-radius:20px;font-weight:bold'>ENTRAR</button></form><br><a href='/registro' style='color:#ffcc00'>Crear cuenta nueva</a></body>"); return
        if path=="/registro":
            self.send_html(f"<body style='background:#000;color:#fff;text-align:center;font-family:sans-serif'><h1>Crear cuenta WILOPROGAMING</h1><form method='POST' action='/registro'><input name='user' placeholder='Usuario ej: wilo_pro' required><br><br><input name='nombre' placeholder='Tu nombre que se va a ver' required><br><br><input type='password' name='pass' placeholder='Clave' required><br><br><button style='background:#ffcc00;padding:12px 30px;border:none;border-radius:20px'>CREAR MI CUENTA</button></form><br><a href='/login' style='color:#ffcc00'>Ya tengo cuenta</a></body>"); return
        if path=="/":
            posts=load(POSTS,[])[::-1]; users=load(USERS,{})
            cards=""
            for p in posts:
                au=users.get(p['autor'],{'nombre':p['autor']}); ver=" ✅" if au.get('verificado') else ""; corona=" 👑" if p['autor']=="wilo" else ""
                media=f"<img src='/file/{p['archivo']}' style='width:100%;border-radius:12px'>" if p['archivo'].endswith(('.jpg','.png','.jpeg')) else f"<video src='/file/{p['archivo']}' controls style='width:100%;border-radius:12px'></video>" if p['archivo'] else ""
                cards+=f"<div style='background:#1a1a1a;margin:12px;padding:12px;border-radius:15px;text-align:left'><b>{au['nombre']}{ver}{corona}</b> <small>@{p['autor']}</small><br><b>{p['titulo']}</b><br>{p.get('desc','')}<br>{media}<br>❤️ {len(p.get('likes',[]))} <a href='/like/{p['id']}' style='color:#ffcc00'>Me gusta</a> | 💬 {len(p.get('coment',[]))}</div>"
            self.send_html(f"<body style='background:#000;color:#fff;font-family:sans-serif;text-align:center'>{self.nav(u)}<h2>👑 Muro WILOPROGAMING</h2><a href='/publicar' style='background:#ffcc00;color:#000;padding:12px 25px;border-radius:20px;text-decoration:none;font-weight:bold'>+ PUBLICAR FOTO / VIDEO</a><br><br>{cards or '<p>Aún no hay publicaciones, Wilo. ¡Sé el primero!</p>'}</body>"); return
        if path=="/perfil":
            self.send_html(f"<body style='background:#000;color:#fff;font-family:sans-serif;text-align:center'>{self.nav(u)}<h2>Mi Perfil - Todas las opciones</h2><form method='POST' action='/perfil' enctype='multipart/form-data'><input name='nombre' value='{u['nombre']}'><br><br><input name='bio' value='{u.get('bio','')}' placeholder='Tu bio'><br><br><input name='color' type='color' value='{u.get('color','#ffcc00')}'><br>Color de tu perfil<br><br><label>📸 Foto de perfil / Logo:</label><br><input type='file' name='foto' accept='image/*'><br><br><button style='background:#ffcc00;padding:12px 30px;border:none;border-radius:20px'>GUARDAR MI PERFIL</button></form><br><b>Tu usuario:</b> @{u['user']}<br><b>Verificado:</b> {'✅ SÍ' if u.get('verificado') else '❌ No, pídele a Wilo'}<br><b>Seguidores:</b> {len(u.get('seguidores',[]))}<br><br><h3>⚙️ Opciones de dueño (solo Wilo)</h3>{'<a href=\"/admin\" style=\"color:#ffcc00\">👑 PANEL ADMIN - Verificar usuarios</a>' if u['user']=='wilo' else 'Solo el dueño Wilo ve esto'} </body>"); return
        if path=="/publicar":
            self.send_html(f"<body style='background:#000;color:#fff;text-align:center;font-family:sans-serif'>{self.nav(u)}<h2>Publicar en WILOPROGAMING</h2><form method='POST' action='/publicar' enctype='multipart/form-data'><input name='titulo' placeholder='Título de tu publicación' required style='width:90%;padding:10px'><br><br><input name='desc' placeholder='Descripción...' style='width:90%;padding:10px'><br><br><input type='file' name='archivo' accept='image/*,video/*' required><br><br><button style='background:#ffcc00;padding:12px 30px;border:none;border-radius:20px'>PUBLICAR</button></form></body>"); return
        if path=="/usuarios":
            users=load(USERS,{})
            lst=""
            for k,v in users.items():
                ver=" ✅" if v.get('verificado') else ""; corona=" 👑" if k=="wilo" else ""
                lst+=f"<div style='background:#1a1a1a;margin:8px;padding:10px;border-radius:12px'>{v['nombre']}{ver}{corona} @{k} - {v.get('bio','')}<br><a href='/privado/{k}' style='color:#00ff88'>💬 Chatear privado</a> | <a href='/seguir/{k}' style='color:#ffcc00'>➕ Seguir</a></div>"
            self.send_html(f"<body style='background:#000;color:#fff;font-family:sans-serif;text-align:center'>{self.nav(u)}<h2>👥 Todos los usuarios</h2>{lst}</body>"); return
        if path=="/chat":
            msgs=load(MSGS,[]); users=load(USERS,{})
            htm=""
            for m in msgs[-50:]:
                au=users.get(m['de'],{'nombre':m['de']}); ver=" ✅" if au.get('verificado') else ""
                htm+=f"<div style='text-align:left;background:#222;margin:5px;padding:8px;border-radius:10px'><b>{au['nombre']}{ver}:</b> {m['texto']}</div>"
            self.send_html(f"<body style='background:#000;color:#fff;font-family:sans-serif;text-align:center'>{self.nav(u)}<h2>💬 Chat General WILOPROGAMING</h2><div style='max-width:600px;margin:auto'>{htm}</div><form method='POST' action='/chat'><input name='m' placeholder='Escribe...' style='width:70%;padding:10px'><button style='background:#ffcc00;padding:10px 20px;border:none;border-radius:20px'>Enviar</button></form></body>"); return
        if path.startswith("/privado/"):
            otro=path.split("/")[-1]; msgs=load("priv_"+otro+"_"+u['user']+".json",[])+load("priv_"+u['user']+"_"+otro+".json",[])
            # Simplificado: un solo archivo por par
            msgs=load(f"priv_{min(otro,u['user'])}_{max(otro,u['user'])}.json",[])
            htm="".join([f"<div style='text-align:left;background:#222;margin:5px;padding:8px;border-radius:10px'><b>{m['de']}:</b> {m['texto']}</div>" for m in msgs[-50:]])
            self.send_html(f"<body style='background:#000;color:#fff;text-align:center;font-family:sans-serif'>{self.nav(u)}<h2>💬 Chat privado con @{otro}</h2><div style='max-width:600px;margin:auto'>{htm}</div><form method='POST' action='/privado/{otro}'><input name='m' style='width:70%;padding:10px' placeholder='Mensaje privado...'><button style='background:#00ff88;padding:10px 20px;border:none;border-radius:20px'>Enviar</button></form></body>"); return
        if path=="/admin" and u['user']=="wilo":
            users=load(USERS,{})
            lst="".join([f"<div style='background:#222;margin:5px;padding:10px;border-radius:10px'>{v['nombre']} @{k} {'✅' if v.get('verificado') else '❌'} <a href='/verificar/{k}' style='color:#ffcc00'>✅ VERIFICAR / QUITAR</a></div>" for k,v in users.items()])
            self.send_html(f"<body style='background:#000;color:#fff;text-align:center;font-family:sans-serif'>{self.nav(u)}<h2>👑 Panel Dueño WILOPROGAMING</h2><p>Solo tú, Wilo, puedes verificar.</p>{lst}</body>"); return
        if path.startswith("/verificar/") and u['user']=="wilo":
            target=path.split("/")[-1]; users=load(USERS,{}); users[target]['verificado']=not users[target].get('verificado'); save(USERS,users)
            self.send_response(302); self.send_header("Location","/admin"); self.end_headers(); return
        if path.startswith("/seguir/"):
            target=path.split("/")[-1]; users=load(USERS,{}); users[target].setdefault('seguidores',[])
            if u['user'] not in users[target]['seguidores']: users[target]['seguidores'].append(u['user'])
            save(USERS,users); self.send_response(302); self.send_header("Location","/usuarios"); self.end_headers(); return
        if path.startswith("/like/"):
            pid=int(path.split("/")[-1]); posts=load(POSTS,[])
            for p in posts:
                if p['id']==pid:
                    p.setdefault('likes',[])
                    if u['user'] not in p['likes']: p['likes'].append(u['user'])
            save(POSTS,posts); self.send_response(302); self.send_header("Location","/"); self.end_headers(); return
        self.send_response(404); self.end_headers()
    def do_POST(self):
        u=get_user(self.headers.get('Cookie'))
        ln=int(self.headers.get('Content-Length',0) or 0); raw=self.rfile.read(ln)
        # Parse multipart simple
        fields={}; files={}
        ctype=self.headers.get('Content-Type','')
        if 'multipart' in ctype:
            boundary=ctype.split('boundary=')[1].encode(); parts=raw.split(b'--'+boundary)
            for part in parts:
                if b'name="' not in part: continue
                name=re.search(rb'name="([^"]+)"',part).group(1).decode()
                if b'filename="' in part and b'filename=""' not in part:
                    fn=re.search(rb'filename="([^"]+)"',part).group(1).decode(); fn=os.path.basename(fn)
                    content=part.split(b'\r\n\r\n',1)[1].rsplit(b'\r\n',1)[0]
                    safe=f"{u['user']}_{len(load(POSTS,[]))}_{fn}" if u else fn
                    open(safe,'wb').write(content); files[name]=safe
                else:
                    try: fields[name]=part.split(b'\r\n\r\n',1)[1].rsplit(b'\r\n',1)[0].decode()
                    except: pass
        else:
            fields={k:v[0] for k,v in urllib.parse.parse_qs(raw.decode()).items()}
        path=urllib.parse.urlparse(self.path).path
        if path=="/registro":
            users=load(USERS,{})
            if fields['user'] in users: self.send_html("Ya existe ese usuario <a href='/registro'>Volver</a>"); return
            users[fields['user']]={'user':fields['user'],'nombre':fields['nombre'],'pass':h(fields['pass']),'bio':'','foto':'','verificado':True if fields['user']=='wilo' else False,'seguidores':[],'color':'#ffcc00'}
            save(USERS,users); self.send_response(302); self.send_header("Location","/login"); self.send_header("Set-Cookie",f"u={fields['user']}; Path=/"); self.end_headers(); return
        if path=="/login":
            users=load(USERS,{})
            # Cuenta dueño por defecto
            if fields['user']=='wilo' and fields['pass']=='wilo123' and 'wilo' not in users:
                users['wilo']={'user':'wilo','nombre':'WILO','pass':h('wilo123'),'bio':'👑 Dueño de WILOPROGAMING','foto':'','verificado':True,'seguidores':[],'color':'#ffcc00'}; save(USERS,users)
            if fields['user'] in users and users[fields['user']]['pass']==h(fields['pass']):
                self.send_response(302); self.send_header("Location","/"); self.send_header("Set-Cookie",f"u={fields['user']}; Path=/"); self.end_headers(); return
            self.send_html("Clave mal <a href='/login'>Volver</a>"); return
        if not u: self.send_response(302); self.send_header("Location","/login"); self.end_headers(); return
        if path=="/perfil":
            users=load(USERS,{}); users[u['user']]['nombre']=fields.get('nombre',u['nombre']); users[u['user']]['bio']=fields.get('bio',''); users[u['user']]['color']=fields.get('color','#ffcc00')
            if 'foto' in files: users[u['user']]['foto']=files['foto']
            save(USERS,users); self.send_response(302); self.send_header("Location","/perfil"); self.end_headers(); return
        if path=="/publicar":
            posts=load(POSTS,[]); posts.append({'id':len(posts)+1,'autor':u['user'],'titulo':fields.get('titulo',''),'desc':fields.get('desc',''),'archivo':files.get('archivo',''),'likes':[],'coment':[]}); save(POSTS,posts)
            self.send_response(302); self.send_header("Location","/"); self.end_headers(); return
        if path=="/chat":
            msgs=load(MSGS,[]); msgs.append({'de':u['user'],'texto':fields.get('m','')[:300]}); save(MSGS,msgs)
            self.send_response(302); self.send_header("Location","/chat"); self.end_headers(); return
        if path.startswith("/privado/"):
            otro=path.split("/")[-1]; fn=f"priv_{min(otro,u['user'])}_{max(otro,u['user'])}.json"; msgs=load(fn,[]); msgs.append({'de':u['user'],'texto':fields.get('m','')[:300]}); save(fn,msgs)
            self.send_response(302); self.send_header("Location",f"/privado/{otro}"); self.end_headers(); return

if __name__=="__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)) or ".")
    # Asegura que wilo existe
    users=load(USERS,{})
    if 'wilo' not in users: users['wilo']={'user':'wilo','nombre':'WILO 👑','pass':h('wilo123'),'bio':'👑 Dueño de WILOPROGAMING','foto':'','verificado':True,'seguidores':[],'color':'#ffcc00'}; save(USERS,users)
    print("WILOPROGAMING V2 prendido en 8888")
    ThreadingHTTPServer(("0.0.0.0",8888),H).serve_forever()
