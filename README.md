# Django · Base

Proyecto base de **Django** listo para desplegar en **Coolify** con Build Pack = Dockerfile.

## Correr en local
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 0.0.0.0:8000   # http://localhost:8000
```
Crear admin: `python manage.py createsuperuser`

## Docker
```bash
docker build -t django-base .
docker run -p 8000:8000 django-base
```

## Coolify
- **Build Pack:** Dockerfile
- **Ports Exposes:** `8000`
- Variables recomendadas: `SECRET_KEY`, `DEBUG=False`, `ALLOWED_HOSTS=tu.dominio`, `CSRF_TRUSTED_ORIGINS=http://tu.dominio`.
- Rutas: `/` (página), `/health/` (JSON), `/admin/` (panel).
