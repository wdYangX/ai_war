#python manage.py makemigrations
python manage.py migrate
python manage.py sync_roles
python manage.py runserver 0.0.0.0:80 --noreload