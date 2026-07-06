"""Rutas del proyecto base."""
import platform
from django.contrib import admin
from django.http import HttpResponse, JsonResponse
from django.urls import path

PAGE = """<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Django · Base</title>
<style>
  :root{{--a:#0C4B33;--b:#092E20}}
  *{{box-sizing:border-box}}
  body{{margin:0;font-family:system-ui,Segoe UI,Roboto,Arial,sans-serif;color:#0f172a;
    background:radial-gradient(900px 500px at 80% -10%,#a7f3d0 0%,transparent 55%),#f1f5f9;
    min-height:100vh;display:grid;place-items:center;padding:2rem}}
  .card{{background:#fff;border:1px solid #e2e8f0;border-radius:18px;padding:2.6rem;max-width:520px;
    box-shadow:0 20px 50px -30px rgba(15,23,42,.4);text-align:center}}
  .logo{{width:64px;height:64px;border-radius:16px;margin:0 auto 1rem;display:grid;place-items:center;
    background:linear-gradient(135deg,var(--a),var(--b));color:#fff;font-size:1.8rem;font-weight:800}}
  h1{{margin:.2rem 0}}
  .pill{{display:inline-block;font-size:.72rem;letter-spacing:.1em;text-transform:uppercase;font-weight:700;
    color:var(--b);background:#d1fae5;padding:.3rem .8rem;border-radius:999px;margin-bottom:.6rem}}
  p{{color:#475569}}
  code{{background:#f1f5f9;padding:.15rem .4rem;border-radius:6px}}
  a.btn{{display:inline-block;margin-top:1rem;background:var(--a);color:#fff;text-decoration:none;
    padding:.7rem 1.2rem;border-radius:10px;font-weight:600}}
</style></head><body>
<div class="card">
  <div class="logo">✔</div>
  <div class="pill">Funcionando</div>
  <h1>Django base</h1>
  <p>Tu proyecto <b>Django</b> está corriendo con <b>gunicorn</b>, listo para Coolify.</p>
  <p>Python <code>{py}</code></p>
  <a class="btn" href="/admin/">Ir al admin</a> &nbsp;
  <a class="btn" href="/health/" style="background:#334155">/health</a>
</div></body></html>"""

def home(request):
    return HttpResponse(PAGE.format(py=platform.python_version()))

def health(request):
    return JsonResponse({"status": "ok", "framework": "django"})

urlpatterns = [
    path("", home),
    path("health/", health),
    path("admin/", admin.site.urls),
]
