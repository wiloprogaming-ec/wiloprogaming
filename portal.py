# PORTAL PRIVADO WILO - By WiloProGaming - Archivo aparte
# Si este archivo falla, servidor.py sigue funcionando
def pagina_portal():
    return """<html><body style="background:#0a0a0a;color:#fff;text-align:center;font-family:Arial;padding:20px">
<h1>🕶️ WILO PRIVADO</h1>
<p>By WiloProGaming - Sin Cookies - Sin Anuncios - Sin Rastreadores</p>
<form action="/anon-go" method="get">
<input name="url" placeholder="Pega el link aqui Ej: https://ejemplo.com" required style="width:90%;padding:14px;border-radius:10px">
<br><br>
<button style="padding:14px;background:#00ff88;border:none;border-radius:10px;font-weight:bold">🚀 ENTRAR PRIVADO</button>
</form>
<p style="font-size:12px;color:#888">El sitio ve la IP del servidor WILO, no la tuya. No usar para banco.</p>
<p>© WiloProGaming</p>
</body></html>"""

def abrir_anonimo(url):
    import urllib.request, re
    if not url.startswith("http"):
        url = "https://" + url
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        data = urllib.request.urlopen(req, timeout=10).read().decode("utf-8", errors="ignore")
        # Quitar scripts de Google
        data = re.sub(r"<script[^>]*google[^>]*>.*?</script>", "", data, flags=re.DOTALL|re.IGNORECASE)
        aviso = '<div style="background:#00ff88;color:#000;text-align:center;padding:10px;font-weight:bold">🕶️ WILO PRIVADO - By WiloProGaming - Sin Cookies - Sin Anuncios</div>'
        return aviso + data
    except Exception as e:
        return f"<h1>WILO PRIVADO</h1><p>No se pudo abrir: {url}</p><p>{e}</p><a href='/anon'>Volver</a>"
