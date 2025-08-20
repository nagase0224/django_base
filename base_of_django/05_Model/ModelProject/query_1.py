import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "ModelProject.settings")
from django import setup

setup()

from ModelApp.models import Students

print(Students.objects.all())
print(Students.objects.all()[:5])
print(Students.objects.all()[5:])
print(Students.objects.all()[5:8])
print(Students.objects.all()[5:8].query)

print(Students.objects.first())

print(Students.objects.filter(name="太郎"))

print(Students.objects.filter(name="太郎", pk__gt=13))  # and

print(Students.objects.filter(name__startswith="太"))
print(Students.objects.filter(name__endswith="郎"))

from django.db.models import Q

print(Students.objects.filter(Q(name="太郎") | Q(pk__gt=10)))
