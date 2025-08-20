import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "ModelProject.settings")
from django import setup

setup()

from datetime import date

from ModelApp.models import Person

person = Person.objects.get(pk=1)
print(person, person.birthday)

person.birthday = date(2001, 1, 1)
# person.save()

persons = Person.objects.filter(first_name="Jiro").all()

for person in persons:
    person.first_name = person.first_name.lower()
    # person.save()

Person.objects.filter(pk=7).update(
    first_name="Saburo",
)
