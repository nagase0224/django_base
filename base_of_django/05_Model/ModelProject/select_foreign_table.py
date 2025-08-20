import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "ModelProject.settings")
from django import setup

setup()

from ModelApp.models import Prefectures, Schools, Students

student = Students.objects.get(pk=1)
print(type(student), student)
print(student.prefecture.name)
print(student.school.name)
print(student.school.prefecture.name)

school = Schools.objects.get(pk=2)
print(school.name)
print(school.students.all())

prefecture = Prefectures.objects.get(pk=1)
print(prefecture.schools.first())


# 1対多
from ModelApp.models import Places, Restaurants

place = Places.objects.get(pk=1)
print(place.restaurant.name)
restaurant = Restaurants.objects.get(pk=1)
print(restaurant.place.name)

# 多対多
from ModelApp.models import Authors, Books

book = Books.objects.get(pk=1)
print(book.authors.all())
author = Authors.objects.get(pk=1)
print(author.books.all())
