# Proyecto Certamen - Sapofrut (Django)

Este proyecto es una pequeña tienda web creada como parte del certamen. Incluye varias apps: `core`, `productos`, `noticias`, `blog`.

Requisitos básicos implementados:
- Múltiples modelos relacionados (`Categoria`, `Proveedor`, `Producto`).
- Admin personalizado para `Producto` con múltiples opciones.
- 404 personalizado con plantilla propia.
- Filtros por `categoria`, `proveedor`, `min_price`, `max_price`.
- Procesador de contexto `core.context_processors.site_info`.
- Formulario de contacto renderizado con `django-crispy-forms`.
- Cada app tiene su `urls.py` y están incluidas en el `ROOT_URLCONF`.

Requisitos para ejecutar localmente:

1. Crear un entorno virtual (recomendado) e instalar dependencias:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Crear y aplicar migraciones (si no están aplicadas):

```powershell
python "proyectos1\manage.py" makemigrations
python "proyectos1\manage.py" migrate
```

3. Crear superusuario (opcional) y ejecutar servidor:

```powershell
python "proyectos1\manage.py" createsuperuser
python "proyectos1\manage.py" runserver
```

4. Notas:
- Para ver la 404 personalizada en desarrollo, pon `DEBUG = False` y añade `ALLOWED_HOSTS = ['127.0.0.1','localhost']` en `proyectos1/web5/settings.py`.
- `django-crispy-forms` debe instalarse; ya está listado en `requirements.txt`.
