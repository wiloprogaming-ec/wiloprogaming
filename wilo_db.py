import os, json, urllib.request, urllib.error
SB_URL=os.environ.get("SUPABASE_URL","").rstrip("/")
SB_KEY=os.environ.get("SUPABASE_ANON","")
def _sb_get():
    if not SB_URL or not SB_KEY: return None
    try:
        req=urllib.request.Request(SB_URL+"/rest/v1/usuarios?select=*", headers={"apikey":SB_KEY,"Authorization":"Bearer "+SB_KEY})
        with urllib.request.urlopen(req, timeout=8) as r:
            rows=json.loads(r.read().decode())
        out={}
        for row in rows:
            out[row["nombre"]]={k:row.get(k) for k in ["clave","frase","juego","nivel","puntos","coins","avatar","verificado","seguidores","siguiendo","notis"]}
            # Supabase devuelve None, lo dejamos en default WILO
            for k,df in [("frase","Soy nuevo en WILO"),("juego","Free Fire"),("nivel",1),("puntos",0),("coins",0),("avatar","😎"),("verificado",False),("seguidores",[]),("siguiendo",[]),("notis",[])]:
                if out[row["nombre"]].get(k) is None: out[row["nombre"]][k]=df
        return out
    except Exception as e:
        print("WILO DB SB GET FALLO:", e); return None
def _sb_upsert(nom, d):
    if not SB_URL or not SB_KEY: return False
    try:
        body=json.dumps({"nombre":nom,"clave":d.get("clave",""),"frase":d.get("frase",""),"juego":d.get("juego","Free Fire"),"nivel":d.get("nivel",1),"puntos":d.get("puntos",0),"coins":d.get("coins",0),"avatar":d.get("avatar","😎"),"verificado":d.get("verificado",False),"seguidores":d.get("seguidores",[]),"siguiendo":d.get("siguiendo",[]),"notis":d.get("notis",[])}).encode()
        req=urllib.request.Request(SB_URL+"/rest/v1/usuarios?on_conflict=nombre", data=body, method="POST", headers={"apikey":SB_KEY,"Authorization":"Bearer "+SB_KEY,"Content-Type":"application/json","Prefer":"resolution=merge-duplicates"})
        with urllib.request.urlopen(req, timeout=8) as r: r.read()
        return True
    except Exception as e:
        print("WILO DB SB SAVE FALLO:", e); return False
def load_usuarios_fallback():
    try: return json.load(open("usuarios.json"))
    except: return {}
def save_usuarios_todo(d):
    # 1. Guardar en JSON local siempre, por si acaso WILO
    try: json.dump(d, open("usuarios.json","w"))
    except: pass
    # 2. Guardar en Supabase cada usuario WILO
    if SB_URL and SB_KEY:
        for nom, dd in d.items(): _sb_upsert(nom, dd)
def load_usuarios():
    sb=_sb_get()
    if sb is not None and len(sb)>0: return sb
    # Si Supabase vacio pero JSON tiene datos, subirlos una vez WILO
    loc=load_usuarios_fallback()
    if loc and SB_URL and SB_KEY: save_usuarios_todo(loc)
    return loc
