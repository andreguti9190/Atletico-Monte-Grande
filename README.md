# Sporting Club Atletico Monte Grande — Sistema de Reservas Deportivas

Plataforma web de gestión y reserva de turnos para el **Sporting Club Atletico Monte Grande**, un complejo deportivo que ofrece canchas de **fútbol 5, fútbol 7 y fútbol 11**.

Los usuarios pueden registrarse, consultar disponibilidad y reservar turnos las 24 horas. El sistema permite a la administración gestionar canchas, clientes, empleados y turnos, con generación automática de credenciales y notificaciones por email.

Desarrollado con **Django 6.0** y **PostgreSQL** (Supabase en producción).

---

## Índice

1. [Cómo funciona](#cómo-funciona)
2. [Tecnologías](#tecnologías)
3. [Estructura del proyecto](#estructura-del-proyecto)
4. [Variables de entorno](#variables-de-entorno)
5. [Instalación local](#instalación-local)
6. [Despliegue en producción](#despliegue-en-producción)
   - [1. Supabase (Base de datos + Almacenamiento)](#1-supabase-base-de-datos--almacenamiento)
   - [2. Render.com (Web Service)](#2-rendercom-web-service)
7. [Credenciales de prueba](#credenciales-de-prueba)

---

## Cómo funciona

### Roles y acceso

El sistema usa **dos modelos de usuario** distintos:

- **`Usuario`** (app `Api`): empleados/administradores del club. Cada usuario tiene un `RolUsuario` (`Rol`), un campo `Activo` y credenciales de acceso.
- **`Cliente`** (app `Reserva`): personas que reservan canchas. Solo guarda nombre y teléfono; no tienen login.

El login es **casero (basado en sesión)**: en `Api/views.py::Login` se valida el `Email` y la `Clave` contra el modelo `Usuario` (se comparan en texto plano) y, si coinciden, se guardan en la sesión:

- `request.session['usuarioId']`
- `request.session['usuarioNombre']`
- `request.session['usuarioRol']`

El rol define qué puede ver cada usuario:

- **`admin`**: acceso al panel de Control (gestión de usuarios y canchas).
- **Cualquier usuario logueado**: acceso al módulo de Reservación (clientes y reservas).
- **Sin sesión**: solo ve la landing pública (Inicio, Nosotros, Contacto, Login).

La navegación de la plantilla base (`Api/templates/Base.html`) muestra u oculta los enlaces "Control", "Reservación" y "Logout" según `request.session.usuarioRol`.

### Módulos

| URL raíz | App | Función |
|---|---|---|
| `/` | `Api` | Página pública: home con reservas del día, nosotros, contacto, login/logout |
| `/control/` | `Control` | Panel admin: CRUD de usuarios y canchas (solo rol `admin`) |
| `/reservacion/` | `Reserva` | CRUD de clientes y reservas, y búsqueda de turnos (requiere sesión) |
| `/admin/` | Django Admin | Panel de administración nativo de Django |

### Flujo de trabajo típico

1. El **admin** crea un empleado en `Control` → el sistema genera una **contraseña aleatoria** (`secrets.token_urlsafe(8)`) y envía un **email con las credenciales** (Gmail SMTP, enviado en un hilo aparte con `threading` para no bloquear la petición).
2. El empleado inicia sesión con esas credenciales.
3. El empleado **carga clientes** y **crea reservas** indicando cliente, cancha, fecha y horario.
4. Al reservar, `ReservaForm.clean()` **valida que no exista** otra reserva con la misma cancha + fecha + horario, solo ofrece canchas activas y limita la fecha de hoy a +31 días.
5. La app `Api/views.py::Home` muestra en la página principal las **reservas del día de hoy**, ordenadas por horario.

### Almacenamiento

- **Imágenes de las canchas**: subidas a **Supabase Storage** (compatible con S3) mediante `django-storages`. El bucket está hardcodeado como `amgmedia` en `Project/Project/settings.py`.
- **Archivos estáticos** (CSS/JS/logo): servidos con **WhiteNoise** tras `collectstatic`.
- **Base de datos**: PostgreSQL (Supabase), configurada con `dj-database-url` a partir de la variable `DATABASE_URL`.

### Notas de seguridad

> El proyecto guarda y compara las contraseñas de los empleados **en texto plano** (campo `Clave` de `Usuario`), no usa el sistema de autenticación de Django. No es un patrón recomendado para producción real; se puede migrar a `AbstractUser` + `make_password()`/`check_password()` en una evolución futura.

---

## Tecnologías

- **Python 3.14+** / **Django 6.0**
- **PostgreSQL** (Supabase) como base de datos
- **Supabase Storage** (S3-compatible) para imágenes
- **Gunicorn** como servidor WSGI
- **WhiteNoise** para servir estáticos
- **Gmail SMTP** para notificaciones por email
- **Bootstrap/CSS propio** en plantillas Django

## Estructura del proyecto

```
Sistema-de-Reservas-Deportivas-Gareis/
├── Project/
│   ├── manage.py
│   ├── Project/           # Configuración global (settings, urls, wsgi)
│   ├── Api/               # Landing pública + login/logout + modelos Usuario/Rol
│   ├── Control/           # Panel admin: usuarios y canchas
│   ├── Reserva/           # Clientes y reservas
│   └── staticfiles/       # Estáticos recolectados (collectstatic)
├── requirements.txt       # Dependencias Python
├── build.sh               # Script de build (instalar, collectstatic, migrate)
└── .env                   # Variables de entorno (no se sube a Git)
```

## Variables de entorno

El proyecto lee la configuración desde un archivo `.env` (con `python-dotenv`):

| Variable | Descripción |
|---|---|
| `DATABASE_URL` | Cadena de conexión PostgreSQL (Supabase) |
| `DEBUG` | `True` en desarrollo, `False` en producción |
| `ACCESS_KEY` | S3 Access Key de Supabase Storage |
| `SECRET_ACCESS_KEY` | S3 Secret Key de Supabase Storage |
| `SUPABASE_URL` | Endpoint S3 de Supabase (`https://<ref>.supabase.co/storage/v1/s3`) |
| `SUPABASE_URL_DOMAIN` | Dominio para construir URLs públicas de las imágenes (`https://<ref>.supabase.co/storage/v1/s3`) |
| `EMAIL_HOST_USER` | Email de Gmail remitente |
| `EMAIL_HOST_PASSWORD` | Contraseña de aplicación de Gmail |

## Instalación local

```bash
git clone <repo-url>
cd Sistema-de-Reservas-Deportivas-Gareis/Project
python -m venv venv

# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

pip install -r ../requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Asegurate de tener el archivo `.env` en la raíz con `DATABASE_URL` apuntando a tu base de datos local o a Supabase, y el resto de variables. Sin `DATABASE_URL` la app no arranca, porque `settings.py` la requiere explícitamente.

---

## Despliegue en producción

Vamos a desplegar con **Supabase** (base de datos PostgreSQL + Storage para imágenes) y **Render.com** (hosting del Web Service). Es la combinación que ya usa el proyecto: Render ejecuta Django, Supabase guarda los datos y las imágenes.

### 1. Supabase (Base de datos + Almacenamiento)

#### 1.1 Crear el proyecto

1. Entrá a [supabase.com](https://supabase.com) y creá una cuenta (o iniciá sesión).
2. Creá un **New project**: elegí región (idealmente la más cercana), nombre y contraseña de base de datos. Guardá la contraseña.
3. Esperá a que termine de aprovisionarse (1-2 minutos).

#### 1.2 Obtener la cadena de conexión (DATABASE_URL)

1. En el panel, andá a **Connect** (o **Project Settings → Database → Connection string**).
2. Copiá la **URI** de conexión, que tiene esta forma:

```
postgresql://postgres.<ref>:<password>@aws-0-<region>.pooler.supabase.com:6543/postgres
```

3. Reemplazá `<password>` por la contraseña real que definiste al crear el proyecto.
4. Esa cadena completa es tu `DATABASE_URL`.

#### 1.3 Crear el bucket de Storage

El código tiene el nombre del bucket hardcodeado como `amgmedia` en `Project/Project/settings.py` (`AWS_STORAGE_BUCKET_NAME`), así que el bucket **debe llamarse exactamente `amgmedia`**:

1. Andá a **Storage** en el menú lateral.
2. **New bucket** → nombre: `amgmedia`.
3. Marcá la opción **Public bucket** (el proyecto usa `AWS_QUERYSTRING_AUTH = False`, las URLs de las imágenes se sirven de forma pública).

#### 1.4 Crear las claves S3 (ACCESS_KEY / SECRET_ACCESS_KEY)

Supabase Storage es compatible con el protocolo S3 de AWS:

1. Andá a **Storage → S3 Access Keys** (o **Settings → API**, según la versión del panel).
2. Creá una nueva **S3 Access Key** (asociada a tu proyecto).
3. Vas a obtener un **Access Key** y un **Secret Access Key**. Son tus `ACCESS_KEY` y `SECRET_ACCESS_KEY`.

#### 1.5 Endpoints S3

- `SUPABASE_URL` (endpoint S3): `https://<ref>.supabase.co/storage/v1/s3`
- `SUPABASE_URL_DOMAIN` (URL pública de las imágenes): `https://<ref>.supabase.co/storage/v1/s3`

Donde `<ref>` es el identificador del proyecto que aparece en la URL del dashboard (ej: `abcdefghijklmnopqrst`).

> Estas claves y valores se configuran como variables de entorno en Render (paso siguiente), nunca las subas a Git.

---

### 2. Render.com (Web Service)

1. Entrá a [render.com](https://render.com) e iniciá sesión (podés usar GitHub).
2. **New → Web Service** y conectá el repositorio de GitHub que contiene este proyecto.
3. Completá la configuración así:

| Campo | Valor |
|---|---|
| **Name** | `sistema-reservas-deportivas` |
| **Region** | La más cercana a tus usuarios (ej: Ohio / Frankfurt) |
| **Runtime** | `Python 3` |
| **Root Directory** | `Project` |
| **Build Command** | `pip install -r ../requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate` |
| **Start Command** | `gunicorn Project.wsgi:application` |
| **Instance Type** | `Free` o `Starter` según el tráfico esperado |

#### 2.1 Variables de entorno

En la sección **Environment**, agregá cada variable:

```
DEBUG=False
DATABASE_URL=<cadena de conexión de Supabase del paso 1.2>
ACCESS_KEY=<S3 Access Key>
SECRET_ACCESS_KEY=<S3 Secret Key>
SUPABASE_URL=https://<ref>.supabase.co/storage/v1/s3
SUPABASE_URL_DOMAIN=https://<ref>.supabase.co/storage/v1/s3
EMAIL_HOST_USER=<tu-email>@gmail.com>
EMAIL_HOST_PASSWORD=<contraseña de aplicación de Gmail>
```

> Para el email: en Gmail activá la **verificación en 2 pasos** y generá una **"Contraseña de aplicación"** desde la cuenta de Google. No uses la contraseña normal de tu cuenta.

#### 2.2 Desplegar

1. Hacé clic en **Create Web Service**.
2. Render va a hacer el build (instalar dependencias → `collectstatic` → `migrate`) y levantar la app con Gunicorn.
3. Cuando el estado pase a **Live**, abrí la URL `https://sistema-reservas-deportivas.onrender.com`.

#### 2.3 Primer superusuario

En el panel de Render, abrí la **Shell** de tu servicio y ejecutá:

```bash
python manage.py createsuperuser
```

Para acceder al Django Admin: `https://sistema-reservas-deportivas.onrender.com/admin/`.

#### 2.4 Extra (opcional)

- **Health check**: en *Settings → Health Check Path* podés poner `/contact/` para que Render detecte si la app está viva.
- **Auto-Deploy**: dejalo activado para que cada push a la rama principal redespliegue automáticamente.
- **Actualizaciones de esquema**: si cambiás los modelos en el futuro, el build ya corre `migrate` automáticamente.

---

## Credenciales de prueba

- Email: `admin@reservas.com`
- Contraseña: `admin123`
