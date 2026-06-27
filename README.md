# Sporting Club Atletico Monte Grande — Sistema de Reservas Deportivas

Plataforma web de gestión y reserva de turnos para el **Sporting Club Atletico Monte Grande**, un complejo deportivo que ofrece canchas de **fútbol 5, fútbol 7 y fútbol 11**.

Los usuarios pueden registrarse, consultar disponibilidad y reservar turnos las 24 horas. El sistema permite a la administración gestionar canchas, clientes, empleados y turnos, con generación automática de credenciales y notificaciones por email.

Desarrollado con **Django 6.0.5** y **SQLite** (o PostgreSQL en producción).

## Requisitos

- Python 3.14.5
- pip

## Instalación local

```bash
git clone <repo-url>
cd Sistema-de-Reservas-Deportivas-Gareis/Project
python -m venv venv

# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

pip install django gunicorn whitenoise psycopg2-binary
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Despliegue en PythonAnywhere

### 1. Subir el proyecto

Desde la consola Bash de PythonAnywhere:

```bash
git clone <repo-url>
cd Sistema-de-Reservas-Deportivas-Gareis/Project
python -m venv venv
source venv/bin/activate
pip install django gunicorn whitenoise psycopg2-binary
python manage.py migrate
python manage.py createsuperuser
```

### 2. Configurar la Web App

En el panel Web de PythonAnywhere:

- **Manual configuration** → Python 3.14.5
- **Source code**: `/home/tu-usuario/Sistema-de-Reservas-Deportivas-Gareis/Project`
- **Working directory**: mismo que source code
- **Virtual env**: `/home/tu-usuario/Sistema-de-Reservas-Deportivas-Gareis/Project/venv`
- **WSGI configuration file**: haz clic y edítalo con el siguiente contenido:

```python
import os
import sys

path = '/home/tu-usuario/Sistema-de-Reservas-Deportivas-Gareis/Project'
if path not in sys.path:
    sys.path.append(path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'Project.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

### 3. Configurar archivos estáticos

En `Project/settings.py`, agregar al final:

```python
STATIC_ROOT = BASE_DIR / 'staticfiles'
```

Luego corre:

```bash
python manage.py collectstatic
```

En el panel Web de PythonAnywhere, agregar en Static files:

- **URL**: `/static/`
- **Directory**: `/home/tu-usuario/Sistema-de-Reservas-Deportivas-Gareis/Project/staticfiles`

### 4. Ajustes de producción

En `Project/settings.py`:

```python
DEBUG = False
ALLOWED_HOSTS = ['tu-usuario.pythonanywhere.com']
```

Luego recargar la web app desde el panel **Web** → botón **Reload**.

### 5. Usar PostgreSQL (opcional pero recomendado)

Desde la consola Bash:

```bash
python manage.py startapp databasename --settings=Project.settings
```

O mejor: activar la base de datos MySQL/PostgreSQL desde la sección **Databases** del panel, y luego configurar `DATABASES` en `settings.py` con los datos que te proporcione PythonAnywhere.

## Credenciales de prueba

- Email: `admin@reservas.com`
- Contraseña: `admin123`
