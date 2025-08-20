import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "AdvancedViewProject.settings")
from django import setup

setup()
from django.contrib.auth.models import User

user = User.objects.get(pk=3)
user.email = "test3@mail.com"
user.save()
