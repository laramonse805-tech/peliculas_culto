# 🎬 Proyecto Culto

Sitio web hecho con **Django** dedicado al cine de culto y los clásicos memorables del séptimo arte. Permite explorar un catálogo de películas, una colección curada y conocer la propuesta del proyecto.

## 📁 Estructura del proyecto

```
peliculas_culto/
└── proyecto_culto/
    └── p_culto/                  # Raíz del proyecto Django
        ├── manage.py
        ├── db.sqlite3
        ├── p_culto/               # Configuración del proyecto
        │   ├── settings.py
        │   ├── urls.py
        │   ├── wsgi.py
        │   └── asgi.py
        └── p_culto_app/           # App principal
            ├── views.py
            ├── urls.py
            ├── models.py
            ├── admin.py
            ├── templates/p_culto_app/
            │   ├── base.html
            │   ├── inicio.html
            │   ├── catalogo.html
            │   ├── coleccion.html
            │   └── nosotros.html
            └── static/p_culto_app/css/
                └── style.css
```

## ✨ Funcionalidades

El proyecto cuenta con 4 vistas principales, todas basadas en templates de Django:

| Ruta | Vista | Descripción |
|---|---|---|
| `/` | Inicio | Página de bienvenida al proyecto |
| `/catalogo/` | Catálogo | Listado de películas de culto con título, año, director, género y sinopsis |
| `/coleccion/` | Colección | Colecciones temáticas curadas (ej. "Clásicos del Cine y Suspensos") |
| `/nosotros/` | Nosotros | Historia y misión del proyecto |

Actualmente, los datos del catálogo y la colección están definidos directamente en `views.py` (no provienen de la base de datos ni de modelos).

## 🛠️ Tecnologías

- **Python 3** + **Django 6.1**
- **SQLite** (base de datos por defecto, aún sin modelos definidos)
- **HTML + CSS** (con fuentes de Google Fonts: *Bebas Neue* e *IBM Plex Mono*)
- Sistema de templates de Django (`base.html` con navbar y bloques heredables)

## 🚀 Cómo ejecutar el proyecto

1. Clona o descomprime el proyecto y ubícate en la carpeta raíz de Django:

   ```bash
   cd peliculas_culto/proyecto_culto/p_culto
   ```

2. (Recomendado) Crea y activa un entorno virtual:

   ```bash
   python -m venv venv
   source venv/bin/activate      # En Windows: venv\Scripts\activate
   ```

3. Instala Django:

   ```bash
   pip install django
   ```

4. Aplica las migraciones:

   ```bash
   python manage.py migrate
   ```

5. Levanta el servidor de desarrollo:

   ```bash
   python manage.py runserver
   ```

6. Abre tu navegador en [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

## 📌 Notas

- `DEBUG = True` y `SECRET_KEY` están en texto plano en `settings.py`: esto es válido para desarrollo, pero **debe cambiarse antes de cualquier despliegue en producción**.
- `models.py` y `admin.py` están vacíos por ahora: el catálogo funciona con datos hardcodeados en las vistas. Un siguiente paso natural sería crear un modelo `Pelicula` y migrar los datos a la base de datos, habilitando además el panel de administración de Django.
- No hay archivo `requirements.txt` incluido; se recomienda generarlo con `pip freeze > requirements.txt` una vez definido el entorno.

## 🔜 Posibles mejoras

- Modelar `Pelicula` y `Coleccion` en `models.py` y migrar los datos estáticos a la base de datos.
- Registrar los modelos en `admin.py` para gestionar el contenido desde el panel de Django.
- Agregar formulario de búsqueda/filtrado en el catálogo.
- Añadir imágenes/pósters de las películas.
