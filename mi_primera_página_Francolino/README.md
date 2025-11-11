# Mi Primera Página - Proyecto Django (Plantilla)

## Requisitos
- Python 3.8+
- Django (instalar con `pip install django`)

## Estructura importante
- `manage.py` - script de gestión
- `mi_primera_pagina_francolino/` - configuración del proyecto
- `AppBlog/` - aplicación con modelos, vistas, formularios y templates
- `templates/` - templates globales (base.html + AppBlog/...)

## Qué incluye este proyecto
- Herencia de HTML (templates/base.html -> templates/AppBlog/*.html)
- **3 modelos**: `Autor`, `Categoria`, `Post`
- Formularios para insertar datos por cada modelo (`forms.py`)
- Formulario para buscar posts por título (en la vista `index`)
- Registro en admin (`AppBlog/admin.py`)
- README (este archivo) indicando cómo probar funcionalidades

## Cómo probar localmente (orden recomendado)
1. Clonar el repositorio o descargar este proyecto.
2. Crear y activar un entorno virtual:
   ```
   python -m venv venv
   venv\Scripts\activate   # Windows
   source venv/bin/activate  # macOS / Linux
   ```
3. Instalar Django:
   ```
   pip install django
   ```
4. Posicionarte en la carpeta donde está `manage.py`.
5. Aplicar migraciones:
   ```
   python manage.py makemigrations
   python manage.py migrate
   ```
6. Crear superusuario (para acceder al admin):
   ```
   python manage.py createsuperuser
   ```
7. Iniciar servidor:
   ```
   python manage.py runserver
   ```
8. Ir a `http://127.0.0.1:8000/` para ver la lista de posts y el buscador.
   - Crear posts, autores y categorías desde las rutas:
     - `/crear/post/`
     - `/crear/autor/`
     - `/crear/categoria/`
   - Panel de administración: `/admin/`

## Notas
- Los archivos son una plantilla y funcionan si corres el proyecto en un entorno con Django instalado.
- Para subir a GitHub: inicializar repo, agregar `.gitignore` (virtualenv, db.sqlite3, __pycache__) y push a tu cuenta.