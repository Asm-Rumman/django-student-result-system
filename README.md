# Django Student Result System

Django app for entering marks, calculating credit-weighted GPA and printing result sheets.

## Features
- Students, subjects (with credit hours) and marks managed in the Django admin
- Letter grades and grade points on a 4.00 scale
- Credit-weighted GPA with automatic fail detection (any F grade)
- Printable result sheet per student at /results/ROLL/

## How to use
These are the app files. Drop them into a Django project (tested with Django 6.1 on Python 3.13):

~~~
django-admin startproject mysite && cd mysite
python manage.py startapp results
# copy models.py, views.py, urls.py, admin.py and the templates/ folder from this repo into results/
~~~

In mysite/settings.py add "results" to INSTALLED_APPS. In mysite/urls.py add:

~~~
path("results/", include("results.urls")),
~~~

~~~
python manage.py makemigrations results
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
~~~

Open http://127.0.0.1:8000/results/ and add data in the admin at http://127.0.0.1:8000/admin/.
