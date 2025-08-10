## Create python enviroment
python -m venv venv
pip freeze

## Install requirements
pip install -r requirements.txt

## Activate the virtual environment
source venv/bin/activate

## To start the application
Python manage.py runserver

## to create the model 
Python manage.py makemigrations
Python manage.py migrate

## To create folders startapp
Python manage.py startapp api

## Creating admin profile
django-admin startproject django_rest_main .
Python manage.py createsuperuser

## Install libraries
pip install djangorestframework
