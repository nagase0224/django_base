import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "FormProject.settings")
from django import setup

setup()

from FormApp.models import Post

Post.objects.filter(pk=3).delete()
