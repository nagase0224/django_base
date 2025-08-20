import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "ModelProject.settings")
from django import setup

setup()

from ModelApp.models import Person

# すべてのレコードを取得
persons = Person.objects.all()

# print(persons)
for person in persons:
    print(person.id, person.salary, person)

# 1件取得,インスタンスを返す
# person = Person.objects.get(first_name="Taro")
person = Person.objects.get(pk=1)
# save可能
print(person)

# フィルター,QuerySetを返す
print("-" * 100)
persons = Person.objects.filter(first_name="Taro").all()
print(persons)
