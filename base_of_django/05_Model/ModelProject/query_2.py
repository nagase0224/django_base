import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "ModelProject.settings")
from django import setup

setup()
from ModelApp.models import Person, Students

ids = [3, 5, 7]
print(Students.objects.filter(pk__in=ids))

print(Students.objects.filter(name__contains="三"))

from datetime import date

person = Person(
    first_name="Jiro",
    last_name="Yamada",
    birthday=date(2000, 1, 1),
    email="aa@mail.com",
    salary=None,
    memo="memo taro",
    web_site="http://taro.com",
)
# person.save()

print(Person.objects.filter(salary__isnull=True))

print(Students.objects.exclude(name="太郎"))

print(Students.objects.values("name", "age"))
students = Students.objects.values("name", "age")
for student in students:
    print(student["name"])

print(Students.objects.order_by("name"))
