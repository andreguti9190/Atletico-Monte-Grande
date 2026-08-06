pip install -r ./requirements.txt
cd Project
python manage.py collectstatic --noinput
python manage.py migrate
