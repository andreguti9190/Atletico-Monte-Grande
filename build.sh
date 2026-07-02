#!/usr/bin/env bash
set -o errexit

# Instalar dependencias
pip install -r requirements.txt

# Recolectar archivos estáticos
python manage.py collectstatic --noinput

# Aplicar migraciones
python manage.py makemigrations
python manage.py migrate

python manage.py shell -c "
from django.contrib.auth import get_user_model

User = get_user_model()

if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser(
        'admin',
        'admin@example.com',
        'Admin12345!'
    )
"
python manage.py shell -c "
from Api.models import Rol

Rol.objects.get_or_create(id=1, defaults={'Nombre': 'Administrador'})
Rol.objects.get_or_create(id=2, defaults={'Nombre': 'Recepcionista'})
"