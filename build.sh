
# Instalar dependencias
pip install -r ./requirements.txt
cd Project
# Aplicar migraciones
python manage.py collectstatic --noinput
python manage.py migrate
