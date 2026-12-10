
import os as _os, urllib.request as _ur, json as _js2
def _sb_url():
    return _os.environ.get("SUPABASE_URL") or _os.environ.get("SB_URL") or _os.environ.get("NEXT_PUBLIC_SUPABASE_URL") or ""
def _sb_key():
    return _os.environ.get("SUPABASE_KEY") or _os.environ.get("SB_KEY") or _os.environ.get("SUPABASE_ANON_KEY") or _os.environ.get("NEXT_PUBLIC_SUPABASE_ANON_KEY") or ""
def guardar_en_supabase(_u, _datos):
    try:
        _url=_sb_url(); _key=_sb_key()
        if not _url or not _key: return False
        _data=_js2.dumps({"usuario":_u,"datos":_datos}).encode()
        _req=_ur.Request(_url.rstrip("/")+"/rest/v1/usuarios", data=_data, headers={"apikey":_key,"Authorization":"Bearer "+_key,"Content-Type":"application/json","Prefer":"resolution=merge-duplicates"}, method="POST")
        _ur.urlopen(_req, timeout=5)
        return True
    except Exception as _e:
        print("SUPABASE GUARDAR ERROR", _e)
        return False
def cargar_desde_supabase():
    try:
        _url=_sb_url(); _key=_sb_key()
        if not _url or not _key: return {}
        _req=_ur.Request(_url.rstrip("/")+"/rest/v1/usuarios?select=usuario,datos", headers={"apikey":_key,"Authorization":"Bearer "+_key})
        _res=_ur.urlopen(_req, timeout=8)
        _lista=_js2.loads(_res.read().decode())
        _out={}
        for _r in _lista:
            _out[_r["usuario"]]=_r["datos"]
        return _out
    except Exception as _e:
        print("SUPABASE CARGAR ERROR", _e)
        return {}
def cargar_usuarios_protegido():
    try:
        _d=_js2.load(open('usuarios.json',encoding='utf-8'))
        if _d: return _d
    except: pass
    _sb=cargar_desde_supabase()
    if _sb:
        _js2.dump(_sb, open('usuarios.json','w',encoding='utf-8'), ensure_ascii=False, indent=2)
        print("RECUPERADOS DESDE SUPABASE:", len(_sb))
        return _sb
    return {}

import http.server, socketserver, os, json, urllib.parse, html
import os as _o
try:
 _o.chdir(_o.path.expanduser("~/WILO-WEB"))
except: pass
PORT=int(os.environ.get("PORT",8000))
def load(n):
    try: return json.load(open(n,encoding="utf-8"))
    except: return {}
def save(n,d): json.dump(d,open(n,"w",encoding="utf-8"),ensure_ascii=False,indent=2)
def users(): return load("usuarios.json")
def foto_wilo():
    try:
        _per=load("perfil.json")
        if isinstance(_per,dict) and _per.get("foto"):
            return _per.get("foto")
    except: pass
    try:
        _u2=load("usuarios.json").get("wilo",{})
        if isinstance(_u2,dict) and _u2.get("foto"):
            return _u2.get("foto")
        if isinstance(_u2,dict) and _u2.get("foto_b64"):
            return _u2.get("foto_b64")
    except: pass
    return ""

def get_u():
    u=users(); return u.get("wilo", {"nombre":"WILO 👑","bio":"👑 Dueño de WILOPROGAMING","foto":"","verificado":True,"color":"#ffcc00","juego":"Free Fire","rango":"Heroico","rol":"Rusher","frase":"No juego por jugar, juego para ganar","cancion":"","nivel":12,"racha":7})
CSS="""
<style>
@keyframes verificado-pro{0%{box-shadow:0 0 10px #ffcc00,0 0 20px #00ccff}50%{box-shadow:0 0 30px #ffcc00,0 0 50px #ff00aa}100%{box-shadow:0 0 10px #ffcc00,0 0 20px #00ccff}}
.avatar-verificado-pro{animation:verificado-pro 1.5s infinite;border:4px solid #ffcc00 !important}
.avatar-superpro{animation:brillo 2s infinite;border:3px solid #ff00aa !important}

@keyframes brillo {0%{box-shadow:0 0 5px #ffcc00}50%{box-shadow:0 0 25px #ffcc00}100%{box-shadow:0 0 5px #ffcc00}}
@keyframes fuego {0%{transform:scale(1)}50%{transform:scale(1.15)}100%{transform:scale(1)}}
@keyframes vip {0%{border-color:#00ccff}50%{border-color:#ff00aa}100%{border-color:#00ccff}}
.avatar-pro{animation:brillo 2s infinite;border:3px solid #ffcc00 !important}
.avatar-vip{animation:vip 2s infinite;border:3px solid #00ccff !important}
.avatar-fuego div:first-child{animation:fuego 1s infinite}
.badge-verificado{background:#0095f6;color:#fff;border-radius:50%;padding:2px 5px;font-size:12px}
.badge-pro{background:#ffcc00;color:#000;border-radius:10px;padding:2px 6px;font-size:11px;font-weight:bold}
.badge-vip{background:#00ccff;color:#000;border-radius:10px;padding:2px 6px;font-size:11px;font-weight:bold}
.wilo-verificado{border:4px solid #ffcc00 !important;animation:brillo 1.5s infinite;position:relative}
.perfil-card{background:#111;border-radius:20px;padding:20px;text-align:center;max-width:400px;margin:20px auto;box-shadow:0 10px 30px rgba(0,0,0,0.5)}
.avatar-wrap{position:relative;width:140px;height:140px;margin:0 auto}
.avatar-wrap img{width:140px;height:140px;border-radius:50%;object-fit:cover;border:4px solid #ffcc00;background:#222}
.camara-btn{position:absolute;bottom:5px;right:5px;background:#ffcc00;color:#000;width:38px;height:38px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:20px;cursor:pointer;border:2px solid #000}
.btn-red{ display:inline-block;padding:12px 22px;border-radius:25px;font-weight:bold;text-decoration:none;margin:6px}
.btn-edit{background:#fff;color:#000}
.btn-foto{background:#ffcc00;color:#000}
.btn-editar-box{background:#1a1a1a;border-radius:18px;padding:18px;max-width:400px;margin:15px auto;text-align:center}
.file-label{display:inline-block;background:#ffcc00;color:#000;padding:14px 25px;border-radius:25px;font-weight:bold;cursor:pointer;font-size:16px}
.file-label input{display:none}
body{background:#0a0a0a;color:#fff;font-family:sans-serif;text-align:center;margin:0;padding:12px}.card{background:#1a1a1a;border-radius:20px;padding:18px;margin:12px auto;max-width:430px;border:1px solid #333;text-align:left}.btn{display:block;background:#00ff88;color:#000;font-weight:bold;text-decoration:none;padding:14px;border-radius:15px;margin:10px auto;max-width:430px}.gold{color:#ffcc00}.crown{font-size:28px;animation:brilla 1.2s infinite}@keyframes brilla{0%{transform:scale(1)}50%{transform:scale(1.2)}100%{transform:scale(1)}}input,select{width:92%;padding:13px;border-radius:12px;border:none;background:#222;color:#fff;margin:6px 0}button{background:#ffcc00;padding:13px 20px;border-radius:12px;font-weight:bold;border:none;width:100%}.marco-ver{border:4px solid #ffcc00;box-shadow:0 0 20px #ffcc00;border-radius:50%}.marco{border:3px solid #00ff88;border-radius:50%}.badge{background:#ffcc00;color:#000;padding:3px 10px;border-radius:20px;font-size:12px;font-weight:bold}</style>"""
JS_AVATAR='<script>function elegirAvatar(id,tipo){if(tipo==\'PAGO\'){location.href=\'/wp-soporte?quiero=avatar\';return}if(tipo==\'VIP\'){alert(\'VIP SOLO PAGOS\');return}if(tipo==\'VERIFICADO\'){alert(\'SOLO VERIFICADOS\');return}localStorage.setItem(\'wilo_avatar\',id);alert(\'AVATAR ELEGIDO\');location.href=\'/perfil\'}</script>'
AVATARES=[
# 2 PREDETERMINADOS GRATIS $0
{'id':'rusher','nom':'RUSHER FUEGO','emo':'🔥 ','col':'#ff3300','tipo':'GRATIS $0'},
{'id':'neon','nom':'NEON GAMER','emo':'🎧','col':'#ff00aa','tipo':'GRATIS $0'},
# 10 SUPER PRO ANIMADOS DE PAGO $0.99
{'id':'rey-fuego-pro','nom':'REY FUEGO PRO','emo':'🔥 ','col':'#ff3300','tipo':'$0.99'},
{'id':'neon-pro','nom':'NEON PRO','emo':'🎧','col':'#ff00aa','tipo':'$0.99'},
{'id':'ninja-pro','nom':'SHADOW NINJA PRO','emo':'🥷','col':'#a100ff','tipo':'$0.99'},
{'id':'dragon-pro','nom':'DRAGON PRO','emo':'🐉','col':'#ff0000','tipo':'$0.99'},
{'id':'rey-oro-pro','nom':'REY DORADO PRO','emo':'👑','col':'#ffcc00','tipo':'$0.99'},
{'id':'dios-pro','nom':'DIOS PRO','emo':'⚡ ','col':'#ffff00','tipo':'$0.99'},
{'id':'faraon-pro','nom':'FARAON PRO','emo':'🏺','col':'#ffcc00','tipo':'$0.99'},
{'id':'samurai-pro','nom':'SAMURAI PRO','emo':'⚔️','col':'#ff0000','tipo':'$0.99'},
{'id':'fuego-rosa-pro','nom':'FUEGO ROSA PRO','emo':'💥','col':'#ff0055','tipo':'$0.99'},
{'id':'galaxia-pro','nom':'GALAXIA PRO','emo':'🌌','col':'#7b00ff','tipo':'$0.99'},
# 5 VERIFICADOS MAS PRO - CON FUNCIONES ESPECIALES Y ANIMADOS - SOLO VERIFICADOS
{'id':'wilo-verificado','nom':'WILO VERIFICADO DIOS','emo':'👑','col':'#ffcc00','tipo':'$0.99'},
{'id':'diamond-vip-ver','nom':'DIAMOND VERIFICADO','emo':'💎','col':'#00ccff','tipo':'$0.99'},
{'id':'legend-verificado','nom':'LEGEND VERIFICADO','emo':'✅ ','col':'#000000','tipo':'$0.99'},
{'id':'reina-galaxia-ver','nom':'GALAXIA VERIFICADA','emo':'👸','col':'#7b00ff','tipo':'$0.99'},
{'id':'rey-inmortal-ver','nom':'REY INMORTAL VERIFICADO','emo':'♛','col':'#ffcc00','tipo':'$0.99'},
]
JS_SUPABASE="<script>var SB_URL='https://pmhzrrnebpjuqujdydst.supabase.co';var SB_ANON='sb_publishable_1nYHyP1QYK3rRNSyzSPraA_ckQ302MK';async function subirFotoLocal(i){var f=i.files[0];if(!f)return;var r=new FileReader();r.onload=async function(){var im=new Image();im.onload=async function(){var c=document.createElement('canvas');c.width=300;c.height=300;c.getContext('2d').drawImage(im,0,0,300,300);var d=c.toDataURL('image/jpeg',0.7);await fetch('/poner-foto',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:'usuario=wilo&foto='+encodeURIComponent(d)});alert('FOTO GUARDADA!');location.href='/perfil';};im.src=r.result;};r.readAsDataURL(f);} function ponerFoto(u){if(!u)return;document.querySelectorAll('.foto-perfil,.avatar-wilo,#miFotoPerfil').forEach(function(im){if(im.src.includes('placeholder')||im.src==''||im.src.endsWith('/')||im.alt=='WILO')im.src=u;});var mf=document.getElementById('miFotoPerfil');if(mf)mf.src=u;document.querySelectorAll('.avatar-wilo,.foto-perfil').forEach(function(x){x.src=u;});}async function cargarFoto(){var guardada=localStorage.getItem('wilo_foto');if(guardada)ponerFoto(guardada);try{var r=await fetch(SB_URL+'/rest/v1/usuarios?nombre=eq.WILO&select=foto',{headers:{apikey:SB_ANON,Authorization:'Bearer '+SB_ANON}});var j=await r.json();if(j[0]&&j[0].foto){ponerFoto(j[0].foto);localStorage.setItem('wilo_foto',j[0].foto);}}catch(e){}}window.addEventListener('load',cargarFoto);</script>"
MUSICA_60S = """<audio id='musicaPerfil' autoplay><source src='{MUSICA}'></audio><script>setTimeout(()=>{let a=document.getElementById('musicaPerfil'); if(a) a.pause();},60000);</script><button onclick="let a=document.getElementById('musicaPerfil'); if(a.paused){a.play();this.innerText='🔊'}else{a.pause();this.innerText='🔇'}">🔊</button>"""
def head(titulo, u):
    c = u.get('color','#ffcc00') if isinstance(u, dict) else '#ffcc00'
    return """<html><head>
<style>
.perfil-pro{position:relative;overflow:hidden;border-radius:20px;padding:20px;background:linear-gradient(135deg,#0a001a,#2a0066,#7b00ff,#ff00aa);background-size:300% 300%;animation:fondoPro 6s ease infinite;border:3px solid #ffcc00;box-shadow:0 0 30px #ffcc00,0 0 60px #7b00ff}
@keyframes fondoPro{0%{background-position:0% 50%}50%{background-position:100% 50%}100%{background-position:0% 50%}}
.foto-pro{width:140px;height:140px;border-radius:50%;object-fit:cover;border:5px solid #ffcc00;box-shadow:0 0 25px #ffcc00,0 0 50px #ff00ff;animation:flotaPro 2s ease-in-out infinite}
@keyframes flotaPro{0%,100%{transform:scale(1)}50%{transform:scale(1.08)}}
.avatar-pro-grande{font-size:110px;animation:giraPro 4s linear infinite,brilloPro 1s infinite;display:inline-block}
@keyframes giraPro{0%{transform:rotate(0deg)}100%{transform:rotate(360deg)}}
@keyframes brilloPro{0%,100%{filter:drop-shadow(0 0 10px #ffcc00)}50%{filter:drop-shadow(0 0 30px #ff00ff)}}
.insignia-pro{background:linear-gradient(45deg,#ffcc00,#ff9900);color:#000;padding:4px 12px;border-radius:20px;font-weight:bold;font-size:13px;box-shadow:0 0 15px #ffcc00}
.estrellas-pro{position:absolute;top:0;left:0;width:100%;height:100%;pointer-events:none;font-size:20px;animation:estrellas 3s linear infinite}
@keyframes estrellas{0%{opacity:0.2}50%{opacity:1}100%{opacity:0.2}}
</style>
<meta name='viewport' content='width=device-width,initial-scale=1'>""" + CSS + JS_AVATAR + JS_SUPABASE + """</head><body><script>if(localStorage.getItem('soy_wilo_dueno')=='SI_SOY_WILO_123'){var b=document.createElement('a');b.href='/panel';b.innerHTML='ADMIN';b.style='position:fixed;bottom:20px;right:20px;background:#ffcc00;color:#000;padding:12px 18px;border-radius:50px;font-weight:bold;text-decoration:none;z-index:999;box-shadow:0 0 20px #ffcc00';document.body.appendChild(b);}</script><h1 style='color:"+c+"'>WILOPROGAMING</h1><div><a href='/' style='color:#fff'>INICIO</a> | <a href='/perfil' style='color:#fff'>MI PERFIL</a> | <a href='/editar' style='color:#fff'>EDITAR</a> | <a href='/buscar' style='color:#fff'>BUSCAR</a> | <a href='/misiones' style='color:#fff'>🎯 MISIONES</a> | <a href='/tienda' style='color:#fff'>🛒 TIENDA</a></div>"""""


def pagina_login():
    return "<html><head><meta name=viewport content='width=device-width, initial-scale=1'><title>WILOPROGAMING</title></head><body style=background:#000;color:#fff;font-family:sans-serif;text-align:center;padding:20px><style>@keyframes parpadeo{0%{opacity:1}50%{opacity:0.3}100%{opacity:1}}.logo-wp{font-size:70px;font-weight:900;color:#ffcc00;-webkit-text-stroke:3px #00ff00;text-shadow:0 0 15px #00ff00,0 0 30px #ffcc00;animation:parpadeo 1s infinite;letter-spacing:5px;margin:10px 0}</style><div class=logo-wp>WP</div><h1 style=color:#ffcc00>WILOPROGAMING</h1><h2>ENTRAR / CREAR CUENTA</h2><form action=/login method=POST style='background:#111;padding:20px;border-radius:15px;max-width:350px;margin:auto'><p>USUARIO</p><input name=usuario required style='width:100%;padding:12px;border-radius:10px'><p>CLAVE</p><input name=clave type=password required style='width:100%;padding:12px;border-radius:10px'><br><br><p>GENERO</p><select name=genero required style='width:100%;padding:12px;border-radius:10px'><option value=''>Elige tu genero</option><option value='Masculino'>Masculino</option><option value='Femenino'>Femenino</option><option value='Otro'>Otro</option><option value='Prefiero no decir'>Prefiero no decir</option></select><p>FECHA DE NACIMIENTO</p><input name=fecha_nacimiento type=date required style='width:100%;padding:12px;border-radius:10px'><p><label><input type=checkbox name=terminos value=si required> Acepto los <a href=/terminos style=color:#ffcc00>Terminos y Condiciones</a> de WILOPROGAMING</label></p><button name=accion value=entrar style='background:#ffcc00;padding:12px;width:100%;border:none;border-radius:10px;font-weight:bold'>ENTRAR</button><br><br><button name=accion value=crear style='background:#00ff88;padding:12px;width:100%;border:none;border-radius:10px;font-weight:bold'>CREAR MI CUENTA</button></form><br><a href=/perfil style=color:#00ccff>Ver perfil de WILO</a><script>let _f=localStorage.getItem('wilo_foto');if(_f){document.querySelectorAll('img').forEach(im=>{im.src=_f;});}</script></body></html>"

class H(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith('/poner-foto'):
            import urllib.parse as _up3
            _u3=_up3.parse_qs(_up3.urlparse(self.path).query).get('u',[''])[0].strip().strip("'").strip('"').strip()
            _h="<html><head><meta name=viewport content='width=device-width, initial-scale=1'></head><body style=background:#000;color:#fff;font-family:sans-serif;text-align:center;padding:20px><div style=font-size:60px;font-weight:900;color:#ffcc00;-webkit-text-stroke:2px #00ff00>WP</div><h1 style=color:#ffcc00>PONER MI FOTO</h1><p></p><input id=usuarioInput value='wilo' style='padding:12px;border-radius:10px;width:80%;max-width:350px;text-align:center'><br><br><img id=vista style='width:140px;height:140px;border-radius:50%;object-fit:cover;border:3px solid #ffcc00;display:none;margin:auto'><br><br><label style='display:block;background:#ffcc00;color:#000;padding:16px;border-radius:15px;font-weight:bold;max-width:350px;margin:auto;cursor:pointer'>ELEGIR FOTO DE MI GALERIA / ARCHIVOS<input type=file id=fotoInput accept='image/*' style='display:none'></label><br><button id=btnGuardar style='display:none;background:#00ff88;padding:14px;width:100%;max-width:350px;border:none;border-radius:12px;font-weight:bold'>GUARDAR MI FOTO</button><p id=msg style=color:#aaa></p><br><a href='javascript:history.back()' style=color:#00ccff>Volver</a><script>var _fotoData='';document.getElementById('fotoInput').onchange=function(e){var f=e.target.files[0];if(!f)return;var r=new FileReader();r.onload=function(){var _img=new Image();_img.onload=function(){var _c=document.createElement('canvas');var _max=300;var _w=_img.width;var _h=_img.height;if(_w>_h){if(_w>_max){_h=_h*_max/_w;_w=_max;}}else{if(_h>_max){_w=_w*_max/_h;_h=_max;}}_c.width=_w;_c.height=_h;_c.getContext('2d').drawImage(_img,0,0,_w,_h);_fotoData=_c.toDataURL('image/jpeg',0.7);var v=document.getElementById('vista');v.src=_fotoData;v.style.display='block';document.getElementById('btnGuardar').style.display='block';document.getElementById('msg').innerText='Foto lista - Dale a GUARDAR';};_img.src=r.result;};r.readAsDataURL(f);};document.getElementById('btnGuardar').onclick=function(){var _u=document.getElementById('usuarioInput').value.trim().toLowerCase();if(!_u){_u='wilo';}if(false){alert('Escribe tu usuario, ejemplo prueba2');return;}if(!_fotoData){alert('Elige una foto primero');return;}document.getElementById('msg').innerText='Subiendo...';fetch('/poner-foto',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:'usuario='+encodeURIComponent(_u)+'&foto='+encodeURIComponent(_fotoData)}).then(()=>{document.getElementById('msg').innerText='FOTO GUARDADA';location.href='/perfil?u='+_u;});};</script></body></html>"
            self.send_response(200);self.send_header('Content-type','text/html; charset=utf-8');self.end_headers();self.wfile.write(_h.encode('utf-8'));return

        if self.path.startswith('/perfil'):
            import urllib.parse as _up2, json as _js2
            _q=_up2.urlparse(self.path).query; _params=_up2.parse_qs(_q); _u=_params.get('u',['wilo'])[0].lower()
            try: _users2=_js2.load(open('usuarios.json',encoding='utf-8'))
            except: _users2={}
            _d=_users2.get(_u, {'nombre':_u.upper(),'bio':'Nuevo en WILOPROGAMING','foto':'','verificado':False,'color':'#ffcc00','juego':'Free Fire','rango':'Diamante','rol':'Rusher','frase':'Voy por la cima','cancion':'','nivel':1,'racha':0})
            _foto=_d.get('foto','')
            _emo_html=f"<div style='font-size:100px;text-align:center'>{_d.get('avatar_emo','')}</div><p style='text-align:center;color:#ffcc00;font-weight:bold'>Avatar: {_d.get('avatar','')}</p>" if _d.get('avatar_emo') else ""; _img=f"<img src='{_foto}' style='width:120px;height:120px;border-radius:50%;object-fit:cover;border:3px solid #ffcc00'>" if _foto else "<div style='width:140px;height:140px;border-radius:50%;background:#000;display:flex;align-items:center;justify-content:center;margin:auto;border:3px solid #00ff00;animation:parpadeo 1s infinite'><span style='font-size:50px;font-weight:900;color:#ffcc00;-webkit-text-stroke:2px #00ff00;text-shadow:0 0 15px #00ff00'>WP</span></div><style>@keyframes parpadeo{0%{opacity:1}50%{opacity:0.3}100%{opacity:1}}</style>"
            _html=f"<html><head><meta name=viewport content='width=device-width, initial-scale=1'><title>{_d.get('nombre','WILO')}</title><style>@keyframes parpadeo{{0%{{opacity:1}}50%{{opacity:0.3}}100%{{opacity:1}}}}.logo-wp{{font-size:70px;font-weight:900;color:#ffcc00;-webkit-text-stroke:3px #00ff00;text-shadow:0 0 15px #00ff00,0 0 30px #ffcc00;animation:parpadeo 1s infinite;letter-spacing:5px;margin:10px 0}}</style></head><body style=background:#000;color:#fff;font-family:sans-serif;text-align:center;padding:20px><div class=logo-wp>WP</div><h1 style=color:#ffcc00>WILOPROGAMING</h1>{_img}{_emo_html}<h2>{_d.get('nombre','WILO')} {'✅' if _d.get('verificado') else ''}</h2><p>{_d.get('bio','')}</p><p>JUEGO: {_d.get('juego','')} | RANGO: {_d.get('rango','')} | ROL: {_d.get('rol','')}</p><p>FRASE: {_d.get('frase','')}</p><p>NIVEL: {_d.get('nivel',1)} | RACHA: {_d.get('racha',0)}</p><br><a href=/login style=color:#00ccff>Salir / Cambiar cuenta</a> | <a href=/poner-foto?u={_u} style=color:#ffcc00>PONER MI FOTO</a> | <a href=/ style=color:#00ccff>Inicio</a></body></html>"
            self.send_response(200);self.send_header('Content-type','text/html; charset=utf-8');self.end_headers();self.wfile.write(_html.encode('utf-8'));return

        if self.path=='/login' or self.path=='/entrar':
            self.send_response(200);self.send_header('Content-type','text/html');self.end_headers();self.wfile.write(pagina_login().encode());return
        if self.path.startswith('/musica/'):
            import os as _os
            _f=self.path.lstrip('/').split('?')[0]
            if _os.path.exists(_f):
                _data=open(_f,'rb').read()
                print('SIRVIENDO MUSICA:', _f, len(_data))
                self.send_response(200); self.send_header('Content-Type','audio/wav'); self.send_header('Content-Length',str(len(_data))); self.end_headers(); self.wfile.write(_data); return
            else:
                # FALLBACK: buscar musica en Supabase
                try:
                    import base64 as _b64
                    _nombre=_f.split('/')[-1].replace('_60s.wav','')
                    _users_m=cargar_usuarios_protegido()
                    _dato=_users_m.get(_nombre,{}).get('musica_b64','')
                    if _dato:
                        _data2=_b64.b64decode(_dato)
                        self.send_response(200); self.send_header('Content-Type','audio/wav'); self.send_header('Content-Length',str(len(_data2))); self.end_headers(); self.wfile.write(_data2); return
                except Exception as _e_m:
                    print('ERROR MUSICA SUPABASE', _e_m)
                print('MUSICA NO EXISTE, BUSCANDO EN SUPABASE:', _f)
                self.send_response(404); self.end_headers(); self.wfile.write(b'NO HAY MUSICA'); return

        # --- Wp soporte ---
        if self.path.startswith('/wp-soporte'):
            import urllib.parse as _up
            _q=_up.urlparse(self.path).query
            _qd=_up.parse_qs(_q)
            _quiero=_qd.get('quiero',['general'])[0]
            _u=users().get('wilo',{})
            _form = "<div style='padding:5px'><h2>[FRASE]  Wp soporte</h2><p>Escribe aqui y WILO te responde. Sin dar tu numero, sin dar tu cuenta.</p><p>Quieres: <b>"+_quiero+"</b></p><form method='POST' action='/wp-soporte' style='display:block;width:100%'><label style='display:block;margin-top:12px'>Tu nombre</label><input name='nombre' required style='display:block;width:100%;box-sizing:border-box;padding:14px;border-radius:10px;border:1px solid #555;background:#222;color:#fff;margin-top:6px'><label style='display:block;margin-top:12px'>WhatsApp o correo</label><input name='contacto' required style='display:block;width:100%;box-sizing:border-box;padding:14px;border-radius:10px;border:1px solid #555;background:#222;color:#fff;margin-top:6px'><label style='display:block;margin-top:12px'>Que quieres?</label><select name='tipo' style='display:block;width:100%;box-sizing:border-box;padding:14px;border-radius:10px;border:1px solid #555;background:#222;color:#fff;margin-top:6px'><option value='comprar'>🛒 Quiero comprar</option><option value='duda'>❓ Tengo una duda</option><option value='reporte'>🚨 Reportar un problema</option><option value='otro'>[FRASE]  Otro mensaje</option></select><label style='display:block;margin-top:12px'>Escribe tu mensaje aqui</label><textarea name='mensaje' rows='5' required style='display:block;width:100%;box-sizing:border-box;padding:14px;border-radius:10px;border:1px solid #555;background:#222;color:#fff;margin-top:6px'>Quiero comprar "+_quiero+" $0.99 - </textarea><button class='btn' type='submit' style='margin-top:14px'>ENVIAR A Wp soporte</button></form><p style='color:#aaa;font-size:12px;margin-top:10px'>WILO te responde en tu WhatsApp o correo. No compartas tu cuenta de banco aqui.</p></div>"
            h=head("Wp soporte",_u)+_form+"<a class='btn' href='/'>VOLVER</a></body></html>"
            self.send_response(200); self.send_header('Content-Type','text/html; charset=utf-8'); self.end_headers(); self.wfile.write(h.encode()); return

        if self.path=="/foto":
            try:
                import base64
                u2=users().get("wilo",{})
                if u2.get("foto_b64"):
                    d=base64.b64decode(u2["foto_b64"]); self.send_response(200); self.send_header("Content-type","image/jpeg"); self.end_headers(); self.wfile.write(d); return
                _f=u2.get("foto","") or "wilo_foto.jpg"
                d=open(_f,"rb").read() if _f.startswith("/") is False and __import__("os").path.exists(_f) else open("wilo_foto.jpg","rb").read(); self.send_response(200); self.send_header("Content-type","image/jpeg"); self.end_headers(); self.wfile.write(d); return
            except:
                self.send_response(302); self.send_header("Location","/"); self.end_headers(); return
        u=get_u(); ver=u.get("verificado",False)
        if self.path=="/":
            corona="<div class='crown'>👑</div>" if ver else ""
            nom=f"<span class='gold'><b>{html.escape(u.get('nombre','WILO'))} 👑 VERIFICADO WILO</b></span>" if ver else f"<b>{html.escape(u.get('nombre','WILO'))}</b>"
            foto=u.get("foto","")
            _fsrc=foto if foto else '/foto'
            foto_html=f"<img src='{_fsrc}' width='110' height='110' class='foto-perfil avatar-wilo' style='border-radius:50%;object-fit:cover;border:3px solid #ffcc00'>"
            badges=" ".join([f"<span class='badge'>{b}</span>" for b in ["🔥  RACHA "+str(u.get("racha",7))+" DÍAS","[NIVEL]  NIVEL "+str(u.get("nivel",12)),"🏅 FUNDADOR"]]) if ver else f"<span class='badge'>🔥  RACHA {u.get('racha',7)} DÍAS</span> <span class='badge'>[NIVEL]  NIVEL {u.get('nivel',12)}</span>"
            musica=f"<p>🎵 Tu canción: {html.escape(u.get('cancion',''))}</p><audio controls src='/musica/{html.escape(u.get('cancion',''))}' style='width:100%'></audio>" if ver and u.get("cancion") else ""
            h=head("INICIO",u)+f"<div class='card' style='border:3px solid {u.get('color','#ffcc00')};text-align:center'>{corona}{foto_html}<h2>{nom}</h2><p>{html.escape(u.get('frase',''))}</p><p>{html.escape(u.get('bio',''))}</p><p>{badges}</p><p>[JUEGO]  {html.escape(u.get('juego',''))} | [COPA]  {html.escape(u.get('rango',''))} | ⚔️ {html.escape(u.get('rol',''))}</p>{musica}</div><a class='btn' href='/perfil'><img class='avatar-wilo' src='{_fsrc}' style='width:120px;height:120px;border-radius:50%;object-fit:cover;border:3px solid #ffcc00;display:block;margin:0 auto'> VER MI PERFIL EXCLUSIVO SÚPER</a><a class='btn' style='background:#ffcc00' href='/editar'>✏️ PERSONALIZAR MI PERFIL</a><div class='card'><h3>👑 ¿Quieres tu Corona?</h3><p>La Corona Dorada es solo para VERIFICADOS WILO. Música, tema animado, nombre dorado y salir primero en buscar.</p><a class='btn' style='background:#ffcc00' href='/quiero-corona'>👑 QUIERO MI CORONA</a></div></body></html>"
            self.send_response(200);self.send_header("Content-type","text/html; charset=utf-8");self.end_headers();self.wfile.write(h.encode());return
        JS_PERFIL='<div style="text-align:center;margin-top:10px"><button onclick="tocarMusicaPerfil()" style="background:#ff00aa;color:#fff;padding:12px 18px;border-radius:12px;font-weight:bold;border:none">TOCA PARA ESCUCHAR MI MUSICA - 1 MINUTO</button><br><br><audio id="musicaPerfil" controls style="width:100%"></audio><br><br><input type="file" id="inputMusicaPerfil" accept="audio/*" style="display:none" onchange="subirMusicaPerfil(this)"><button onclick="document.getElementById(\'inputMusicaPerfil\').click()" style="background:#00ff88;color:#000;padding:10px 14px;border-radius:10px;font-weight:bold;border:none">CAMBIAR MUSICA</button> <button onclick="eliminarMusicaPerfil()" style="background:#ff3333;color:#fff;padding:10px 14px;border-radius:10px;font-weight:bold;border:none">ELIMINAR MUSICA</button><p id="nombreMusicaPerfil" style="color:#ffcc00;font-size:12px"></p></div><script>function tocarMusicaPerfil(){var a=document.getElementById("musicaPerfil");var _u_tocar=(new URLSearchParams(location.search).get("u")||localStorage.getItem("wilo_usuario")||"wilo"); a.src="/musica/"+_u_tocar+"_60s.wav"; a.load();var _old=localStorage.getItem("wilo_musica_cortada")||localStorage.getItem("wilo_musica"); a.onerror=function(){if(_old){a.src=_old; a.play();}};if(a.src){if(a.paused){a.play();}else{a.pause();}setTimeout(function(){a.pause();},60000);}else{alert("No tienes musica - Toca CAMBIAR MUSICA y sube una");}}function subirMusicaPerfil(inp){var f=inp.files[0]; if(!f)return; if(f.size>200*1024*1024){alert("Pesa mas de 200MB");return;} alert("Cortando 1 minuto y subiendo al servidor - max 4MB"); var ctx=new AudioContext(); f.arrayBuffer().then(function(buf){ctx.decodeAudioData(buf,function(audio){var rate=audio.sampleRate; var len=Math.floor(60*rate); var off=new OfflineAudioContext(1,len,rate); var src=off.createBufferSource(); src.buffer=audio; src.connect(off.destination); src.start(0,0); off.startRendering().then(function(cortado){ var wav=audioBufferToWavMono(cortado,22050); if(!window.audioBufferToWavMono){alert("Falta funcion wav, sube desde EDITAR");return;} var fd=new FormData(); fd.append("musica", new Blob([wav],{type:"audio/wav"}), "wilo_60s.wav"); fetch("/subir_musica_cortada?u="+(new URLSearchParams(location.search).get("u")||localStorage.getItem("wilo_usuario")||"wilo"),{method:"POST",body:fd}).then(r=>r.text()).then(tx=>{alert("✅  MUSICA SUBIDA AL SERVIDOR - Todos la escuchan"); location.reload();});});});});}function eliminarMusicaPerfil(){fetch("/eliminar_musica",{method:"POST"});localStorage.removeItem("wilo_musica_cortada");localStorage.removeItem("wilo_musica");localStorage.removeItem("MIX_CORTADO");var a=document.getElementById("musicaPerfil");a.pause();a.removeAttribute("src");a.load();document.getElementById("nombreMusicaPerfil").innerText="Musica eliminada";alert("MUSICA ELIMINADA");}window.addEventListener("load",function(){var a=document.getElementById("musicaPerfil");var m=localStorage.getItem("wilo_musica_cortada")||localStorage.getItem("wilo_musica");if(m&&a){a.src=m;document.getElementById("nombreMusicaPerfil").innerText="Musica cargada - Toca para escuchar";}});</script>'
        if self.path=="/perfil":
            ver2=ver; nom2=f"<span class='gold'><b>{html.escape(u.get('nombre',''))} 👑</b></span>" if ver2 else html.escape(u.get("nombre",""))
            h=head("PERFIL",u)+f"<div class='card' style='border:3px solid {u.get('color','#ffcc00')};text-align:center'><h2><img class='avatar-wilo' src='/foto' style='width:120px;height:120px;border-radius:50%;object-fit:cover;border:3px solid #ffcc00;display:block;margin:0 auto'> PERFIL SÚPER</h2>{JS_PERFIL}<h2>{nom2}</h2><p>🎨 Color: {html.escape(u.get('color',''))}</p><p>[JUEGO]  Juego: {html.escape(u.get('juego',''))}</p><p>[COPA]  Rango: {html.escape(u.get('rango',''))}</p><p>⚔️ Rol: {html.escape(u.get('rol',''))}</p><p>📝 Frase: {html.escape(u.get('frase',''))}</p><p>📖 Bio: {html.escape(u.get('bio',''))}</p><p>🔥  Racha: {u.get('racha',7)} días | [NIVEL]  Nivel: {u.get('nivel',12)}</p>{'<p>👑 <b>VERIFICADO WILO - Corona Dorada Activa</b><br>✅  Música ✅  Tema Animado ✅  Nombre Dorado ✅  Primero en Buscar</p>' if ver2 else '<p>🔒 No verificado - <a href=/quiero-corona style=color:#ffcc00>Quiero mi Corona</a></p>'}</div><a class='btn' href='/editar'>✏️ EDITAR PERFIL</a><a class='btn' href='/'>🏠 VOLVER</a></body></html>"
            # AVATAR_EN_PERFIL
            if u.get('avatar_emo'):
                h=h.replace('PERFIL SÚPER', 'PERFIL SÚPER</h2><p style="text-align:center;font-size:110px">'+u.get('avatar_emo')+'</p><p style="text-align:center">Avatar: '+u.get('avatar','')+'</p><h2 style="display:none">')
            
            # PERFIL_SUPER_PRO - si es PRO, perfil entero se vuelve PRO
            try:
                _avp = u.get('avatar','') if isinstance(u, dict) else ''
                _fotop = u.get('foto','') if isinstance(u, dict) else ''
                _nomp = u.get('nombre','WILO') if isinstance(u, dict) else 'WILO'
                if _avp == 'galaxia-pro':
                    _bloque_pro = f"<div class='perfil-pro'><div class='estrellas-pro'>✨ [NIVEL]  ✨ [NIVEL]  ✨ [NIVEL]  ✨ [NIVEL] </div><div style='text-align:center'><div class='avatar-pro-grande'>🌌</div><br><span class='insignia-pro'>👑 PRO VERIFICADO</span><br><br>"
                    if _fotop:
                        _bloque_pro += f"<img src='{_fotop}' class='foto-pro'><br><br><div style='color:#fff;font-size:22px;font-weight:bold'>{_nomp} 👑</div><div style='color:#ffcc00;font-weight:bold'>GALAXIA PRO - EXCLUSIVO</div><div style='color:#fff;font-size:12px'>Este perfil es PRO - Solo los que pagan lo tienen</div>"
                    else:
                        _bloque_pro += f"<div style='color:#fff;font-size:22px;font-weight:bold'>{_nomp} 👑</div><div style='color:#ffcc00;font-weight:bold'>GALAXIA PRO</div><div style='color:#fff;font-size:12px'>Sube tu foto en EDITAR para ponerla aqui</div>"
                    _bloque_pro += "</div></div>"
                    h = h.replace("PERFIL SÚPER", f"PERFIL SÚPER<br>{_bloque_pro}")
            except Exception as _e: print("PRO ERR",_e)

            
            # FOTO_MAS_AVATAR_JUNTOS - tu foto se mantiene + tu avatar arriba
            try:
                _des_f=load("desbloqueados.json"); _per_f=load("perfil.json")
                _av_f=_per_f.get('avatar','') if isinstance(_per_f,dict) else ''
                if not _av_f and 'WILO' in _des_f: _av_f=_des_f['WILO']
                _mapa_f={'galaxia-pro':('🌌','GALAXIA PRO'),'rey-fuego-pro':('👑','REY FUEGO PRO'),'dios-pro':('⚡ ','DIOS PRO'),'dragon-pro':('🐉','DRAGON PRO')}
                if _av_f in _mapa_f:
                    _emo_f,_nom_f=_mapa_f[_av_f]
                    # No quitamos tu <img src='/foto'>, solo agregamos tu avatar ENCIMA de tu foto
                    _bloque_f=f'<div style="text-align:center"><div style="font-size:110px">{_emo_f}</div><div style="color:#ffcc00;font-weight:bold">{_nom_f}</div><div style="color:#aaa;font-size:12px"></div></div>'
                    h=h.replace('PERFIL SÚPER', f'PERFIL SÚPER</h2>{_bloque_f}<h2 style="display:none">')
            except Exception as _e: print("FOTO AVATAR ERR",_e)

            self.send_response(200);self.send_header("Content-type","text/html; charset=utf-8");self.end_headers();self.wfile.write(h.encode());return
        if self.path.startswith("/elegir/"):
            # PERMISO_PANEL_ELEGIR - si el panel ya te dio este avatar, DEJAR USARLO aunque no seas verificado
            try:
                _idx_e=int(self.path.split("/elegir/")[1].split("?")[0].split("/")[0])
                _des_e=load("desbloqueados.json"); _ver_e=load("verificados.json"); _per_e=load("perfil.json")
                _nom_e=_per_e.get('nombre','WILO').upper() if isinstance(_per_e,dict) else 'WILO'
                # Mismos IDs que usa tu EDITAR: 0=RUSHER, 1=NEON, 2=REY, 3=REINA, 4=NINJA, 5=FUEGO, 6=DIAMOND, 7=LEGEND, 8=GALAXIA
                _ids_e=['rusher','neon','rey-fuego-pro','reina-galaxia-ver','ninja-pro','fuego-pro','diamond-pro','legend-pro','galaxia-pro']
                _need_e=_ids_e[_idx_e] if 0 <= _idx_e < len(_ids_e) else ''
                # Si el panel te dio EXACTAMENTE ese avatar, o te dio cualquier avatar y eres WILO, te dejamos pasar
                _tiene_panel=(_nom_e in _des_e and _des_e[_nom_e]==_need_e) or (_need_e in list(_des_e.values())) or ('WILO' in _des_e and _des_e['WILO']==_need_e) or (_nom_e in _ver_e)
                if _tiene_panel:
                    # Le guardamos el avatar y lo mandamos a MI PERFIL, sin pasar por el BLOQUEADO
                    _per_e['avatar']=_need_e
                    _mapa_emo={'rusher':'🔥','neon':'🎧','rey-fuego-pro':'👑','reina-galaxia-ver':'👸','ninja-pro':'🥷','fuego-pro':'💥','diamond-pro':'💎','legend-pro':'✅','galaxia-pro':'🌌'}
                    _per_e['avatar_emo']=_mapa_emo.get(_need_e,'🔥')
                    _per_e['avatar_nombre']=_need_e
                    # Guardar tambien en usuarios.json para que /perfil lo vea
                    try:
                        _uu=users(); _w=_uu.get('wilo',{})
                        _w['avatar']=_need_e; _w['avatar_emo']=_mapa_emo.get(_need_e,'🔥'); _w['avatar_nombre']=_need_e
                        _uu['wilo']=_w; save('usuarios.json',_uu)
                    except Exception as _e2: print('ELEGIR SYNC ERR',_e2)
                    # Guardamos en perfil.json
                    _per_e['foto']=load("perfil.json").get('foto','') if isinstance(load("perfil.json"),dict) else ''
                    # NUNCA_BORRAR_FOTO - tu foto se mantiene aunque cambies avatar
                    save("perfil.json", _per_e)
                    h=head("AVATAR LISTO",_nom_e)+f"<div class='card'><h2>AVATAR PUESTO - EXCLUSIVO</h2><p>Ya tienes - PRO 3D $0.99 -  - PRO 3D $0.99 -  - PRO 3D $0.99 -  {_need_e}</p><a href='/perfil' style='display:block;background:#00ff88;color:#000;padding:14px;border-radius:12px;text-align:center;font-weight:bold'>VER MI PERFIL EXCLUSIVO</a></div>"
                    self.send_response(200); self.send_header('Content-type','text/html; charset=utf-8'); self.end_headers(); self.wfile.write(h.encode()); return
            except Exception as _e: print("PERMISO ELEGIR ERR",_e)

            # BLOQUEO_ELEGIR VIEJO QUITADO
            try:
                _idx=int(self.path.split("/elegir/")[1].split("?")[0])
                if _idx>=2:
                    _des2=load("desbloqueados.json"); _ver2=load("verificados.json")
                    _u2=load("perfil.json"); _n2=_u2.get('nombre','WILO').upper() if isinstance(_u2,dict) else 'WILO'
                    _ids2=['rusher','neon','rey-fuego-pro','reina-galaxia-ver','ninja-pro','fuego-pro','diamond-pro','legend-pro','galaxia-pro']
                    _need=_ids2[_idx] if _idx < len(_ids2) else ''
                    _ok2=(_n2 in _des2 and _des2[_n2]==_need) or (_n2 in _ver2) or (_need in str(_des2.values()))
                    if not _ok2:
                        h=head("BLOQUEADO",_n2)+"<div class='card'><h2>🔒 BLOQUEADO</h2><p>Este avatar es de PAGO / VIP. Pide a WILO que te lo desbloquee en el panel.</p><a href='/editar' style='display:block;background:#ffcc00;color:#000;padding:14px;border-radius:12px;text-align:center;font-weight:bold'>⬅️ VOLVER A EDITAR</a></div>"
                        self.send_response(200); self.send_header('Content-type','text/html; charset=utf-8'); self.end_headers(); self.wfile.write(h.encode()); return
            except Exception as _e: print("ELEGIR CHECK ERR",_e)

            try:
                n=int(self.path.split("/")[-1])
            except:
                n=0
            NOM=['RUSHER FUEGO','NEON GAMER','REY DORADO','REINA DORADA','SHADOW NINJA','FUEGO ROSA','DIAMOND VIP','LEGEND VERIFICADO','GALAXIA']
            TIP=['GRATIS $0','GRATIS $0','$0.99','$0.99','$0.99','$0.99','$0.99','$0.99','$0.99']
            EMO=['🔥 ','🎧','👑','👸','🥷','💥','💎','✅ ','🌌']
            if n<0 or n>=len(NOM):
                n=0
            if TIP[n]!='GRATIS $0':
                h=head("BLOQUEADO",u)+"<div class='card'><h2>🔒 "+NOM[n]+" BLOQUEADO</h2><p>Este avatar es "+TIP[n]+". Escribe en Wp soporte para desbloquearlo por $0.99</p><a class='btn' href='/editar'>VOLVER A AVATARES</a></div></body></html>"
            else:
                u['avatar']=NOM[n]
                u['avatar_emo']=EMO[n]
                uu=users(); uu['wilo']=u; save('usuarios.json',uu)
                h=head("ELEGIDO",u)+"<div class='card'><h2>✅  AVATAR ELEGIDO</h2><p style='text-align:center;font-size:100px'>"+EMO[n]+"</p><p style='text-align:center'>Te elegiste <b>"+NOM[n]+"</b></p><a class='btn' href='/perfil'>VER MI PERFIL EXCLUSIVO</a></div></body></html>"
            self.send_response(200);self.send_header('Content-type','text/html; charset=utf-8');self.end_headers();self.wfile.write(h.encode());return
        JS_CANCION='<script>function subirCancion(inp){var f=inp.files[0]; if(!f) return; if(f.size>200*1024*1024){alert("Tu archivo pesa mas de 200MB, elige uno mas liviano");return;} var desde=parseInt(document.querySelectorAll("input[type=number]")[0].value||0); var hasta=parseInt(document.querySelectorAll("input[type=number]")[1].value||60); if(hasta-desde>60){hasta=desde+60; alert("Solo 1 minuto, te lo ajusto a "+desde+" a "+hasta);} if(hasta-desde<=0){alert("Pon desde y hasta bien");return;} alert("Cortando tu mix: del segundo "+desde+" al "+hasta+" - Solo 1 minuto, max 4MB"); var ctx=new AudioContext(); f.arrayBuffer().then(function(buf){ctx.decodeAudioData(buf,function(audio){var rate=audio.sampleRate; var len=Math.floor((hasta-desde)*rate); var off=new OfflineAudioContext(1, len, rate); var src=off.createBufferSource(); src.buffer=audio; src.connect(off.destination); src.start(0, desde); off.startRendering().then(function(cortado){ var wav=audioBufferToWavMono(cortado,22050); if(wav.byteLength>4*1024*1024){alert("Tu minuto cortado pesa "+(wav.byteLength/1024/1024).toFixed(2)+"MB, pasa de 4MB. Elige otra parte mas suave");return;} var fd=new FormData(); fd.append("musica", new Blob([wav],{type:"audio/wav"}), "wilo_60s.wav"); fetch("/subir_musica_cortada?u="+(new URLSearchParams(location.search).get("u")||localStorage.getItem("wilo_usuario")||"wilo"),{method:"POST",body:fd}).then(r=>r.text()).then(tx=>{alert("✅  MUSICA SUBIDA - "+(wav.byteLength/1024/1024).toFixed(2)+"MB, 1 minuto - Todos la escuchan en tu perfil"); location.href="/perfil?u="+(new URLSearchParams(location.search).get("u")||localStorage.getItem("wilo_usuario")||"wilo");}).catch(e=>alert("Error subiendo: "+e));});});});} function audioBufferToWavMono(buf, newRate){ var ch=buf.getChannelData(0); var ratio=buf.sampleRate/newRate; var newLen=Math.floor(ch.length/ratio); var out=new Int16Array(newLen); for(var i=0;i<newLen;i++){ var s=ch[Math.floor(i*ratio)]||0; out[i]=Math.max(-1,Math.min(1,s))*32767; } var wav=new ArrayBuffer(44+out.length*2); var v=new DataView(wav); function ws(o,s){for(var i=0;i<s.length;i++)v.setUint8(o+i,s.charCodeAt(i));} ws(0,"RIFF"); v.setUint32(4,36+out.length*2,true); ws(8,"WAVE"); ws(12,"fmt "); v.setUint32(16,16,true); v.setUint16(20,1,true); v.setUint16(22,1,true); v.setUint32(24,newRate,true); v.setUint32(28,newRate*2,true); v.setUint16(32,2,true); v.setUint16(34,16,true); ws(36,"data"); v.setUint32(40,out.length*2,true); for(var i=0;i<out.length;i++)v.setInt16(44+i*2,out[i],true); return wav; }</script>'
        if self.path=="/editar":
            h=head("EDITAR",u)+f"<div class='card'><h2>✏️ <h2>🎭 ELIGE TU AVATAR</h2><p style='text-align:center;color:#aaa'>PACK AVATAR 3D SUPER PRO - Desde GRATIS $0 hasta $0.99</p>___GRID_AVATAR___📸 MI FOTO DE PERFIL<br><label class='file-label'>📸 ELEGIR FOTO <input type='file' accept='image/*' onchange='subirFotoLocal(this)' style='display:none'></label><p style='color:#aaa;font-size:12px'>Sube tu foto y le saldra a TODOS</p><br><div class='card' style='text-align:center;border:2px solid #ff00aa'><h3>🎵 MI MUSICA - 1 MINUTO DESTACADO</h3><p style='color:#aaa;font-size:13px'>GRATIS si eres VERIFICADO o PAGASTE $0.99 - Tu momento de 1 minuto</p><label for='inputMusica' style='display:block;background:#ff00aa;color:#fff;padding:16px;border-radius:15px;font-weight:bold;cursor:pointer;text-align:center'>🎵 TOCA AQUI PARA ELEGIR TU MUSICA DEL CELULAR<br><small style='color:#fff'></label><br><div style='margin-top:10px;color:#fff;text-align:center'>Desde que segundo empieza: <input type='number' placeholder='ej: 45' min='0' max='300' style='width:70px;padding:8px;border-radius:8px;text-align:center'> seg<br>Hasta que segundo termina: <input type='number' placeholder='ej: 105' min='0' max='300' style='width:70px;padding:8px;border-radius:8px;text-align:center'> seg<br><small style='color:#aaa'>Maximo 1 minuto - Elige tu mejor parte</small></div><input type='file' id='inputMusica' accept='audio/*,.mp3,.m4a,.wav' onchange='subirCancion(this)' style='display:none'></label><p style='color:#aaa;font-size:12px'>Si eres NORMAL, paga $0.99 para desbloquear<br><a href='/wp-soporte?quiero=musica' style='display:block;background:#25D366;color:#fff;padding:14px;border-radius:12px;text-align:center;font-weight:bold;text-decoration:none;margin-top:10px'>[FRASE]  Wp soporte - COMPRAR MUSICA $0.99</a></p></div><h2>{JS_CANCION}PERSONALIZA TU PERFIL - PARA TODOS</h2><form method='POST' action='/editar'><label>🎨 Color de tu perfil</label><select name='color'><option value='#ffcc00'>🟡 Dorado WILO</option><option value='#ff0055'>🔴 Rojo Fuego</option><option value='#a100ff'>🟣 Morado Neón</option><option value='#00ff88'>🟢 Verde Neón</option><option value='#00ccff'>🔵 Azul Hielo</option></select><label>[JUEGO]  Tu Juego</label><select name='juego'><option>Free Fire</option><option>COD Mobile</option><option>Fortnite</option><option>PUBG</option><option>Roblox</option></select><label>[COPA]  Tu Rango</label><select name='rango'><option>Bronce</option><option>Plata</option><option>Oro</option><option>Platino</option><option>Diamante</option><option>Heroico</option><option>Leyenda</option></select><label>⚔️ Tu Rol</label><select name='rol'><option>Rusher</option><option>Sniper</option><option>Soporte</option><option>Francotirador</option><option>Capitán</option></select></label><label>📝 Tu Frase Gamer</label><input name='frase' value='{html.escape(u.get('frase',''))}' maxlength='80'></label><label>📖 Tu Bio</label><input name='bio' value='{html.escape(u.get('bio',''))}' maxlength='120'>"
            if ver: h+=f""
            h+="<button>💾 GUARDAR MI PERFIL SÚPER</button></form></div><a class='btn' href='/perfil'>Ver Perfil</a></body></html>"
            
            try:
                _des=load("desbloqueados.json"); _ver=load("verificados.json"); _nom=u.get('nombre','WILO')
                _tiene=(_nom in _des) or ('WILO' in _des) or (_nom in _ver) or ('WILO' in _ver)
                if _tiene:
                    h=h.replace("🔒 PAGO","✅ DESBLOQUEADO").replace("🔒 VIP","✅ DESBLOQUEADO").replace("🔒 VERIFICADO","✅ DESBLOQUEADO")
            except: pass
            
            try:
                _des=load("desbloqueados.json"); _ver=load("verificados.json"); _nom=u.get('nombre','WILO')
                _tiene=(_nom in _des) or ('WILO' in _des) or (_nom in _ver) or ('WILO' in _ver)
                if _tiene:
                    h=h.replace("🔒 PAGO","✅ DESBLOQUEADO").replace("🔒 VIP","✅ DESBLOQUEADO").replace("🔒 VERIFICADO","✅ DESBLOQUEADO")
            except: pass
            
            try:
                _des=load("desbloqueados.json"); _ver=load("verificados.json")
                _nom=u.get('nombre','WILO').upper()
                _mi_avatar=_des.get(_nom,'')
                _soy_ver=_nom in _ver or 'WILO' in _ver
                _grid=""
                _avatares=[('RUSHER','🔥','GRATIS $0','0'),('NEON','🎧','GRATIS $0','1'),('REY DORADO','👑','$0.99','2'),('REINA','👸','$0.99','3'),('NINJA','🥷','$0.99','4'),('FUEGO','💥','$0.99','5'),('DIAMOND','💎','$0.99','6'),('LEGEND','👑','$0.99','7'),('GALAXIA','🌌','$0.99','8')]
                _ids=['rusher','neon','rey-fuego-pro','reina-galaxia-ver','ninja-pro','fuego-pro','diamond-pro','legend-pro','galaxia-pro']
                for _i,(_n,_e,_tip,_idx) in enumerate(_avatares):
                    _id=_ids[_i]
                    # GRATIS $0 siempre desbloqueado. PRO solo si es el que le diste en panel o si es verificado
                    _ok=(_i<2) or (_mi_avatar==_id) or (_soy_ver and _i>=2) or (_mi_avatar!='' and _id in str(_des.values()))
                    _txt="✅ DESBLOQUEADO" if _ok else f"🔒 {_tip}"
                    _grid+=f"<a href='/elegir/{_idx}' style='box-sizing:border-box;width:calc(33.33% - 8px);margin:0;padding:12px 4px;text-align:center;word-break:break-word;border-radius:12px;background:#222;color:#fff;border:1px solid #444'><div style='font-size:35px'>{_e}</div><div style='font-size:11px'>{_n}</div><div style='font-size:10px'>{_txt}</div></a>"
                h=h.replace("___GRID_AVATAR___", f"<div id='gridAvatar' style='display:flex;flex-wrap:wrap;justify-content:center;gap:8px'>{_grid}</div>")
            except Exception as _e: print("GRID ERR",_e)

            self.send_response(200);self.send_header("Content-type","text/html; charset=utf-8");self.end_headers();self.wfile.write(h.encode());return
        if self.path=="/buscar":
            h=head("BUSCAR",u)+f"<div class='card'><h2>🔍 BUSCAR</h2><p>👑 Los Verificados salen primero</p><div style='border:2px solid #ffcc00;padding:12px;border-radius:15px'><b class='gold'>{html.escape(u.get('nombre','WILO'))} 👑 VERIFICADO</b><br><span>[JUEGO]  {html.escape(u.get('juego',''))} - [COPA]  {html.escape(u.get('rango',''))}</span></div></div><a class='btn' href='/'>Volver</a></body></html>"
            self.send_response(200);self.send_header("Content-type","text/html; charset=utf-8");self.end_headers();self.wfile.write(h.encode());return
        if self.path=="/quiero-corona":
            c=load("quiero_corona.json"); c["total"]=c.get("total",0)+1; save("quiero_corona.json",c)
            h=head("CORONA",u)+f"<div class='card' style='text-align:center'><div class='crown'>👑</div><h2>¡ANOTADO, GAMER!</h2><p>Ya eres el # {c['total']} que quiere su Corona Dorada.</p><p>WILO te avisará cuando se active el Verificado.</p></div><a class='btn' href='/'>Volver</a></body></html>"
            self.send_response(200);self.send_header("Content-type","text/html; charset=utf-8");self.end_headers();self.wfile.write(h.encode());return

        if self.path=="/misiones":
            _m = [
              ("📸 Poner tu foto de galeria", "foto" in u and bool(u.get("foto")), "🎵 Musica 24h"),
              ("📝 Poner tu frase", bool(u.get("frase")), "🎵 Musica 24h"),
              ("🔥 Racha 3 dias", u.get("racha",0)>=3, "🎬 Avatar 3D 24h"),
              ("🔥 Racha 7 dias", u.get("racha",0)>=7, "🎨 Tema Animado 24h"),
              ("🏆 Nivel 12", u.get("nivel",0)>=12, "👑 Puedes pedir VERIFICADO"),
            ]
            _h = head("MISIONES",u) + "<div class='card' style='text-align:center'><h2>🎯 MISIONES DIA A DIA</h2><p>Racha: "+str(u.get("racha",0))+" | Nivel: "+str(u.get("nivel",0))+"</p>"
            for _tit,_ok,_prem in _m:
                _h += f"<div style='border:2px solid {'#00ff88' if _ok else '#ffcc00'};padding:12px;margin:8px;border-radius:12px'><b>{_tit}</b><br>{'✅ COMPLETADA' if _ok else '🔒 PENDIENTE'}<br>Premio: {_prem}</div>"
            _h += "<p>Si eres WILO ADMIN / VERIFICADO, tienes TODO desbloqueado siempre.</p><a class='btn' href='/perfil'>👤 MI PERFIL</a><a class='btn' href='/'>🏠 INICIO</a></div></body></html>"
            self.send_response(200);self.send_header("Content-type","text/html; charset=utf-8");self.end_headers();self.wfile.write(_h.encode());return
        if self.path=="/tienda":
            _es_admin = u.get("correo","")=="wiloprogaming.ec@gmail.com" or u.get("verificado")
            _h = head("TIENDA",u) + "<div class='card' style='text-align:center'><h2>🛒 TIENDA WILO</h2><p>Tu Racha: "+str(u.get("racha",0))+" | Nivel: "+str(u.get("nivel",0))+"</p>"
            _items = [
              ("🎵 Musica 24h", "Necesitas: Foto + Frase", bool(u.get("foto")) and bool(u.get("frase"))),
              ("🎬 Avatar 3D 24h", "Necesitas: Racha 3", u.get("racha",0)>=3),
              ("🎨 Tema Animado 24h", "Necesitas: Racha 7", u.get("racha",0)>=7),
              ("👑 VERIFICADO", "Necesitas: Nivel 12 + Pedir a WILO", u.get("nivel",0)>=12),
            ]
            for _tit,_req,_ok in _items:
                _key='musica'
                if 'Avatar' in _tit: _key='avatar'
                if 'Tema' in _tit: _key='tema'
                if 'VERIFICADO' in _tit: _key='verificado'
                _btn=''
                _txt='BLOQUEADO - Completa MISIONES'
                _col='#ffcc00'
                if _ok or _es_admin:
                    _txt='DESBLOQUEADO'
                    _col='#00ff88'
                    _btn='<br><button onclick="alert(\'ACTIVADO WILO!\');localStorage.setItem(\'wilo_'+_key+'\',\'on\')" style="background:#00ff88;padding:10px 18px;border-radius:20px;font-weight:bold">ACTIVAR AHORA</button>'
                _h += '<div style="border:2px solid '+_col+';padding:12px;margin:8px;border-radius:12px"><b>'+_tit+'</b><br>'+_req+'<br>'+_txt+_btn+'</div>'
            _h += "<a class='btn' href='/misiones'>🎯 IR A MISIONES</a><a class='btn' href='/perfil'>👤 MI PERFIL</a></div></body></html>"
            self.send_response(200);self.send_header("Content-type","text/html; charset=utf-8");self.end_headers();self.wfile.write(_h.encode());return
        if self.path=="/panel":
            if False: # sin bloqueo
                h=head("PANEL",u)+"<div class='card'><h2>SOLO WILO</h2><p>Solo el VERIFICADO puede entrar.</p></div></body></html>"
                self.send_response(200);self.send_header("Content-type","text/html; charset=utf-8");self.end_headers();self.wfile.write(h.encode());return
            desblo=load("desbloqueados.json")
            verif=load("verificados.json")
            musica_l=load("musica_comprada.json")
            lista_des="<br>".join([f"{k} -> {v} <a href='/panel-quitar-avatar?nombre={k}' style='color:red'>[QUITAR]</a>" for k,v in desblo.items()]) if desblo else "Nadie"
            lista_ver="<br>".join([f"{k} <a href='/panel-quitar-verificado?nombre={k}' style='color:red'>[QUITAR VERIFICADO]</a>" for k in verif.keys()]) if verif else "Solo tu, Wilo"
            lista_mus="<br>".join([f"{k} <a href='/panel-quitar-musica?nombre={k}' style='color:red'>[QUITAR]</a>" for k in musica_l.keys()]) if musica_l else "Nadie"
            h=head("PANEL CONTROL WILO",u)+"<div class='card' style='text-align:center'><h2>PANEL DE CONTROL - WILO</h2><p>Da y quita acceso, Wilo. Tu mandas aqui.</p></div>"
            h+=f"<div class='card'><h3>DAR / QUITAR VERIFICADO</h3><form method='POST' action='/panel-verificar'><input name='nombre' placeholder='Nombre del chico' required><button>DAR VERIFICADO</button></form><p><b>Verificados:</b><br>{lista_ver}</p></div>"
            h+=f"<div class='card'><h3>DAR / QUITAR AVATAR PRO</h3><form method='POST' action='/panel-avatar'><input name='nombre' placeholder='Nombre del chico' required><select name='avatar'><option value='galaxia-pro'>GALAXIA PRO</option><option value='rey-fuego-pro'>REY FUEGO PRO</option><option value='dios-pro'>DIOS PRO</option><option value='dragon-pro'>DRAGON PRO</option></select><button>DAR AVATAR</button></form><p><b>Con avatar:</b><br>{lista_des}</p></div>"
            _ban = load("baneados.json")
            _us = load("usuarios.json")
            lista_ban="<br>".join([f"{k} <a href='/panel-quitar-ban?nombre={k}' style='color:#00ff88'>[QUITAR BAN]</a>" for k in _ban.keys()]) if _ban else "Nadie baneado"
            lista_us="<br>".join([f"{k} - NIVEL:{v.get('nivel',1) if isinstance(v,dict) else 1} RACHA:{v.get('racha',0) if isinstance(v,dict) else 0}" for k,v in _us.items()]) if _us else "No hay usuarios"
            h+=f"<div class='card'><h3>BANEAR USUARIO</h3><form method='POST' action='/panel-ban'><input name='nombre' placeholder='Nombre del chico' required><button style='background:#ff0000'>BANEAR</button></form><p><b>Baneados:</b><br>{lista_ban}</p></div>"
            h+=f"<div class='card'><h3>CAMBIAR NIVEL / RACHA</h3><form method='POST' action='/panel-nivel'><input name='nombre' placeholder='Nombre del chico' required><input name='nivel' type='number' placeholder='Nivel ej: 10' required><input name='racha' type='number' placeholder='Racha ej: 5' required><button>CAMBIAR</button></form><p><b>Usuarios:</b><br>{lista_us}</p></div>"
            h+=f"<div class='card'><h3>BORRAR USUARIO</h3><form method='POST' action='/panel-borrar-usuario'><input name='nombre' placeholder='Nombre del chico' required><button style='background:#ff0055'>BORRAR</button></form></div>"
            h+=f"<div class='card'><h3>DAR / QUITAR MUSICA</h3><form method='POST' action='/panel-musica'><input name='nombre' placeholder='Nombre del chico' required><button>DAR MUSICA</button></form><p><b>Con musica:</b><br>{lista_mus}</p></div>"
            h+=f"<div class='card'><h3>✏️ CAMBIAR NOMBRE - WILO</h3><p>Tu nombre actual es: <b>{u.get('nombre','WILO')}</b></p><form method='POST' action='/panel-cambiar-nombre'><input name='nombre' placeholder='Nuevo nombre' required><button>CAMBIAR NOMBRE</button></form></div>"
            # --- MENSAJES Wp soporte en Panel ---
            try:
                import json as _jm
                try: _ms=_jm.load(open('mensajes.json'))
                except: _ms=[]
                _html_ms="<div class='card'><h3>[FRASE]  MENSAJES DE Wp soporte - "+str(len(_ms))+"</h3>"
                if not _ms:
                    _html_ms+="<p>Todavia nadie escribio a Wp soporte.</p>"
                else:
                    for _m in reversed(_ms[-20:]):
                        _idx = len(_ms)-1-_ms.index(_m) if _m in _ms else 0
                        _contacto_limpio=''.join([c for c in str(_m.get('contacto','')) if c.isdigit()])
                        _link_resp=f"https://wa.me/{_contacto_limpio}" if len(_contacto_limpio)>=7 else "#"
                        _html_ms+=f"<div style='border:1px solid #555;padding:10px;border-radius:10px;margin:8px 0;background:#111'><b>{_m.get('nombre','?')}</b> - {_m.get('contacto','?')}<br><small style='color:#ffcc00'>{_m.get('tipo','')} - {_m.get('mensaje','')}</small><br><a href='{_link_resp}' target='_blank' style='display:inline-block;background:#25D366;color:#fff;padding:8px 12px;border-radius:8px;text-decoration:none;margin-top:8px;font-weight:bold'>📲 RESPONDER</a> <a href='/panel-borrar-mensaje?i={_idx}' style='display:inline-block;background:#ff0055;color:#fff;padding:8px 12px;border-radius:8px;text-decoration:none;margin-top:8px;font-weight:bold' onclick=\"return confirm('¿Borrar este mensaje?')\">🗑️ BORRAR</a></div>"
                _html_ms+="</div>"
                h+=_html_ms
            except Exception as e:
                print('ERROR PANEL MENSAJES:',e)
            h+="<a class='btn' href='/'>VOLVER</a></body></html>"
            self.send_response(200);self.send_header("Content-type","text/html; charset=utf-8");self.end_headers();self.wfile.write(h.encode());return
        if self.path.startswith("/panel-quitar-avatar"):
            import urllib.parse
            q=urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query); n=q.get('nombre',[''])[0]
            d=load("desbloqueados.json"); d.pop(n,None); save("desbloqueados.json",d)
            self.send_response(303); self.send_header('Location','/panel'); self.end_headers(); return
        if self.path.startswith("/panel-quitar-verificado"):
            import urllib.parse
            q=urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query); n=q.get('nombre',[''])[0]
            d=load("verificados.json"); d.pop(n,None); save("verificados.json",d)
            self.send_response(303); self.send_header('Location','/panel'); self.end_headers(); return
        if self.path.startswith("/panel-quitar-musica"):
            import urllib.parse
            q=urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query); n=q.get('nombre',[''])[0]
            d=load("musica_comprada.json"); d.pop(n,None); save("musica_comprada.json",d)
            self.send_response(303); self.send_header('Location','/panel'); self.end_headers(); return

        
        

        if self.path=="/soy-wilo":
            self.send_response(200);self.send_header("Content-type","text/html; charset=utf-8");self.end_headers();self.wfile.write(h.encode());return
        if self.path=="/soy-wilo":
            h=head("SOY WILO",u)+"<div class='card'><h2>SOLO WILO DUENO</h2><p>Escribe tu clave secreta, Wilo.</p><form onsubmit=\"if(document.getElementById('clave').value=='WILO_DUENO_123'){localStorage.setItem('soy_wilo_dueno','SI_SOY_WILO_123');alert('Listo Wilo');location.href='/panel';}else{alert('Clave mal');} return false;\"><input id='clave' placeholder='Tu clave secreta' type='password' required><button>ACTIVAR MI CELULAR COMO DUENO</button></form></div></body></html>"
            self.send_response(200);self.send_header("Content-type","text/html; charset=utf-8");self.end_headers();self.wfile.write(h.encode());return
        return super().do_GET()
    def do_POST(self):
        if self.path=='/poner-foto':
            import urllib.parse as _up4, json as _js4
            _len4=int(self.headers.get('Content-Length',0)); _data4=self.rfile.read(_len4).decode(); _f4=_up4.parse_qs(_data4)
            _u4=(_f4.get('usuario',[''])[0] or '').strip().lower(); _foto4=_f4.get('foto',[''])[0] or ''
            _foto4=_foto4.replace(' ', '+') if _foto4.startswith('data:image') else _foto4
            try: _users4=_js4.load(open('usuarios.json',encoding='utf-8'))
            except: _users4={}
            if _u4 in _users4:
                _users4[_u4]['foto']=_foto4
                _js4.dump(_users4, open('usuarios.json','w',encoding='utf-8'), ensure_ascii=False, indent=2)
                _msg4='FOTO GUARDADA'
            else: _msg4='USUARIO NO EXISTE'
            self.send_response(200);self.send_header('Content-type','text/html; charset=utf-8');self.end_headers();self.wfile.write((f'<meta http-equiv="refresh" content="1;url=/perfil?u={_u4}"><h1 style="color:#ffcc00;text-align:center;font-family:sans-serif">{_msg4}</h1>').encode('utf-8'));return

        if self.path=='/login':
            import urllib.parse as _up, json as _js
            _len=int(self.headers.get('Content-Length',0)); _data=self.rfile.read(_len).decode(); _f=_up.parse_qs(_data)
            _u=(_f.get('usuario',[''])[0] or '').strip().lower(); _c=_f.get('clave',[''])[0] or ''; _acc=_f.get('accion',['entrar'])[0]; _gen=_f.get('genero',[''])[0] or ''; _nac=_f.get('fecha_nacimiento',[''])[0] or ''; _ter=_f.get('terminos',[''])[0] or ''
            try: _users=cargar_usuarios_protegido()
            except: _users={}
            if _acc=='crear':
                if not _u or len(_u)<3: _msg='USUARIO MINIMO 3 LETRAS'
                elif _u in _users: _msg='ESE USUARIO YA EXISTE - ELIGE OTRO'
                elif _acc=='crear' and _ter!='si': _msg='DEBES ACEPTAR TERMINOS Y CONDICIONES'
                elif _acc=='crear' and not _gen: _msg='ELIGE TU GENERO'
                elif _acc=='crear' and not _nac: _msg='PON TU FECHA DE NACIMIENTO'
                else:
                    _users[_u]={'nombre':_u.upper(),'bio':'Nuevo en WILOPROGAMING','foto':'','verificado':False,'color':'#ffcc00','juego':'Free Fire','rango':'Diamante','rol':'Rusher','frase':'Voy por la cima','cancion':'','nivel':1,'racha':0,'clave':_c,'genero':_gen,'fecha_nacimiento':_nac,'terminos':True,'avatar':'','avatar_emo':''}
                    _js.dump(_users, open('usuarios.json','w',encoding='utf-8'), ensure_ascii=False, indent=2)
                    guardar_en_supabase(_u, _users.get(_u,{}))
                    _msg='CUENTA CREADA - '+_u
            else:
                if _u in _users and _users[_u].get('clave')==_c: _msg='BIENVENIDO '+_u.upper()
                elif _u=='wilo' and _c=='wilo123': _msg='BIENVENIDO WILO DUENO'
                else: _msg='USUARIO O CLAVE MAL - Dale a CREAR MI CUENTA'
            self.send_response(200);self.send_header('Content-type','text/html');self.end_headers();self.wfile.write(('<meta http-equiv="refresh" content="1;url=/perfil?u='+_u+'"><h1 style="color:#ffcc00;text-align:center;font-family:sans-serif">'+_msg+'</h1><br><center><a href="/login">Volver</a> | <a href="/perfil">Ir a perfil</a></center>').encode());return

        if self.path=='/eliminar_musica':
            try:
                import os as _os2
                _os2.remove('musica/wilo_60s.wav')
            except: pass
            try:
                import os as _os3
                _os3.remove('static/musica/wilo_60s.wav')
            except: pass
            try:
                self.send_response(200)
                self.send_header('Content-type','text/plain')
                self.end_headers()
                self.wfile.write(b'ELIMINADA')
            except: pass
            return

        # --- RECIBIR MUSICA ---
        if self.path=='/subir_musica_cortada':
            try:
                _len=int(self.headers.get('Content-Length') or 0)
                _body=self.rfile.read(_len)
                print('SUBIR MUSICA BODY LEN:', len(_body))
                _start=_body.find(b'\r\n\r\n')
                _data=_body[_start+4:] if _start!=-1 else b''
                _end=_data.rfind(b'\r\n--')
                if _end!=-1: _data=_data[:_end]
                print('SUBIR MUSICA DATA LEN:', len(_data))
                if len(_data)==0:
                    self.send_response(400); self.end_headers(); self.wfile.write(b'VACIO'); return
                if len(_data)>4*1024*1024:
                    self.send_response(400); self.end_headers(); self.wfile.write(b'MAS DE 4MB'); return
                import os as _os
                _os.makedirs('musica', exist_ok=True)
                import urllib.parse as _up2
                _q=_up2.urlparse(self.path).query
                _params=_up2.parse_qs(_q)
                _u_musica=(_params.get('u',['wilo'])[0] or 'wilo').strip().lower()
                open(f'musica/{_u_musica}_60s.wav','wb').write(_data)
                # Guardar tambien en usuarios.json + Supabase para que NO se borre con parches
                try:
                    import json as _jsm
                    _users_m=_jsm.load(open('usuarios.json',encoding='utf-8'))
                    if _u_musica in _users_m:
                        _users_m[_u_musica]['musica_b64']=base64.b64encode(_data).decode()
                        _users_m[_u_musica]['cancion']=f'{_u_musica}_60s.wav'
                        _jsm.dump(_users_m, open('usuarios.json','w',encoding='utf-8'), ensure_ascii=False, indent=2)
                        guardar_en_supabase(_u_musica, _users_m[_u_musica])
                except Exception as _e2:
                    print('MUSICA SUPABASE ERROR', _e2)
                print('MUSICA GUARDADA OK:', len(_data))
                self.send_response(200); self.end_headers(); self.wfile.write(b'OK'); return
            except Exception as e:
                print('ERROR MUSICA:', e)
                self.send_response(500); self.end_headers(); return

        # --- Wp soporte POST ---
        if self.path=='/wp-soporte':
            import urllib.parse as _up2
            ln=int(self.headers.get('Content-Length',0))
            d=_up2.parse_qs(self.rfile.read(ln).decode())
            try:
                import json as _j
                try: ms=_j.load(open('mensajes.json'))
                except: ms=[]
                ms.append({"nombre":d.get('nombre',[''])[0],"contacto":d.get('contacto',[''])[0],"mensaje":d.get('mensaje',[''])[0],"tipo":"wp-soporte"})
                open('mensajes.json','w').write(_j.dumps(ms))
            except Exception as e: print('ERROR WP SOPORTE:',e)
            _u2=users().get('wilo',{})
            h2=head("Wp soporte",_u2)+"<div class='card'><h2>✅  ENVIADO A Wp soporte</h2><p>WILO ya vio tu mensaje y te va a responder.</p><a class='btn' href='/'>VOLVER</a></div></body></html>"
            self.send_response(200); self.send_header('Content-Type','text/html; charset=utf-8'); self.end_headers(); self.wfile.write(h2.encode()); return

        if self.path=='/panel-ban':
            _d=parse_qs(self.rfile.read(int(self.headers.get('Content-Length',0))).decode())
            _n=_d.get('nombre',[''])[0].strip()
            _b=load("baneados.json"); _b[_n]=True; save("baneados.json",_b)
            self.send_response(303); self.send_header('Location','/panel'); self.end_headers(); return
        if self.path.startswith("/panel-quitar-ban"):
            _n=parse_qs(urlparse(self.path).query).get('nombre',[''])[0]
            _b=load("baneados.json"); _b.pop(_n,None); save("baneados.json",_b)
            self.send_response(303); self.send_header('Location','/panel'); self.end_headers(); return
        if self.path=='/panel-nivel':
            _d=parse_qs(self.rfile.read(int(self.headers.get('Content-Length',0))).decode())
            _n=_d.get('nombre',[''])[0].strip()
            _u=load("usuarios.json")
            if _n not in _u: _u[_n]={}
            if not isinstance(_u[_n],dict): _u[_n]={}
            _u[_n]['nivel']=int(_d.get('nivel',['1'])[0]); _u[_n]['racha']=int(_d.get('racha',['0'])[0]); save("usuarios.json",_u)
            self.send_response(303); self.send_header('Location','/panel'); self.end_headers(); return
        if self.path=='/panel-borrar-usuario':
            _d=parse_qs(self.rfile.read(int(self.headers.get('Content-Length',0))).decode())
            _n=_d.get('nombre',[''])[0].strip()
            _u=load("usuarios.json"); _u.pop(_n,None); save("usuarios.json",_u)
            _v=load("verificados.json"); _v.pop(_n,None); save("verificados.json",_v)
            _b=load("baneados.json"); _b.pop(_n,None); save("baneados.json",_b)
            self.send_response(303); self.send_header('Location','/panel'); self.end_headers(); return
        if self.path=='/panel-cambiar-nombre':
            import urllib.parse
            l=int(self.headers.get('Content-Length',0)); d=urllib.parse.parse_qs(self.rfile.read(l).decode()); n=d.get('nombre',[''])[0].strip()
            if n:
                p=load("perfil.json"); p['nombre']=n; save("perfil.json",p)
            self.send_response(303); self.send_header('Location','/'); self.end_headers(); return

        if self.path=='/panel-verificar':
            import urllib.parse
            l=int(self.headers.get('Content-Length',0)); d=urllib.parse.parse_qs(self.rfile.read(l).decode()); n=d.get('nombre',[''])[0].strip()
            v=load("verificados.json"); v[n]=True; save("verificados.json",v)
            self.send_response(303); self.send_header('Location','/panel'); self.end_headers(); return
        if self.path=='/panel-avatar':
            import urllib.parse
            l=int(self.headers.get('Content-Length',0)); d=urllib.parse.parse_qs(self.rfile.read(l).decode()); n=d.get('nombre',[''])[0].strip().upper(); av=d.get('avatar',['galaxia-pro'])[0]
            v=load("desbloqueados.json"); v[n]=av; save("desbloqueados.json",v)
            self.send_response(303); self.send_header('Location','/panel'); self.end_headers(); return
        if self.path=='/panel-musica':
            import urllib.parse
            l=int(self.headers.get('Content-Length',0)); d=urllib.parse.parse_qs(self.rfile.read(l).decode()); n=d.get('nombre',[''])[0].strip()
            v=load("musica_comprada.json"); v[n]=True; save("musica_comprada.json",v)
            self.send_response(303); self.send_header('Location','/panel'); self.end_headers(); return

        if self.path=='/subir_cancion':
            try:
                import cgi, os
                os.makedirs('musica', exist_ok=True)
                form=cgi.FieldStorage(fp=self.rfile, headers=self.headers, environ={'REQUEST_METHOD':'POST','CONTENT_TYPE':self.headers.get('Content-Type')})
                item=form['cancion'] if 'cancion' in form else None
                if item is not None and getattr(item,'filename',None):
                    data=item.file.read()
                    nombre=item.filename
                    open('musica/'+nombre,'wb').write(data)
                    uu=users(); cur=uu.get('wilo',{})
                    _pf=load('perfil.json')
                    if isinstance(_pf,dict):
                        for _k in ['foto','foto_b64','avatar','avatar_emo','avatar_nombre']:
                            if not cur.get(_k) and _pf.get(_k): cur[_k]=_pf.get(_k)
                    _foto_vieja=cur.get('foto','') or cur.get('foto_b64',''); cur['cancion']=nombre; uu['wilo']=cur; save('usuarios.json',uu); save('perfil.json',cur)
            except Exception as e:
                print('ERROR CANCION:', e)
            self.send_response(200); self.end_headers(); return

        if self.path=='/editar':
            import urllib.parse
            l=int(self.headers.get('Content-Length',0))
            datos=urllib.parse.parse_qs(self.rfile.read(l).decode())
            uu=users(); cur=uu.get('wilo',{})
            for k in ['color','juego','rango','rol','frase','bio','cancion']:
                if k in datos: cur[k]=datos[k][0]
            uu['wilo']=cur; save('usuarios.json',uu)
            self.send_response(303); self.send_header('Location','/perfil'); self.end_headers(); return
        if self.path=='/subir_foto':
            try:
                import cgi
                form=cgi.FieldStorage(fp=self.rfile, headers=self.headers, environ={'REQUEST_METHOD':'POST','CONTENT_TYPE':self.headers.get('Content-Type')})
                item=form['foto'] if 'foto' in form else None
                if isinstance(item, list):
                    item = next((x for x in item if getattr(x,'filename',None)), item[0] if item else None)
                if item is not None and getattr(item,'filename',None):
                    data=item.file.read()
                    if data:
                        open('wilo_foto.jpg','wb').write(data)
                        u=users(); cur=u.get('wilo',{}); cur['foto']='wilo_foto.jpg'; u['wilo']=cur; save('usuarios.json',u); save('perfil.json',cur)
            except Exception as e:
                print('ERROR FOTO:', e)
            self.send_response(303); self.send_header('Location','/perfil'); self.end_headers(); return
        ln=int(self.headers.get("Content-Length",0)); d=urllib.parse.parse_qs(self.rfile.read(ln).decode())
        u=users(); cur=u.get("wilo",{}); _fv=cur.get("foto","") or cur.get("foto_b64",""); _av=cur.get("avatar_emo",""); cur.update({k:v[0] for k,v in d.items() if k in ["color","juego","rango","rol","frase","bio","cancion"]}); cur["foto"]=_fv or cur.get("foto",""); cur["avatar_emo"]=_av or cur.get("avatar_emo",""); u["wilo"]=cur; save("usuarios.json",u); save("perfil.json",cur)
        self.send_response(303);self.send_header("Location","/perfil");self.end_headers()
print("WILOPROGAMING V5 PERFIL SUPER PRENDIDO en PORT")
socketserver.TCPServer(("",PORT),H).serve_forever()

# AVATAR_PUESTO_BONITO_3D

CSS_3D = "<style>.card-3d{transform:perspective(600px) rotateX(5deg);box-shadow:0 10px 30px rgba(123,0,255,.6);border:2px solid #ffcc00;transition:.3s}.card-3d:hover{transform:perspective(600px) rotateX(0) scale(1.05)}</style>"

CSS_3D = "<style>.card-3d{transform:perspective(600px) rotateX(5deg);box-shadow:0 10px 30px rgba(123,0,255,.6);border:2px solid #ffcc00;transition:.3s}.card-3d:hover{transform:perspective(600px) rotateX(0) scale(1.05)}</style>"

