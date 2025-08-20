import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "ModelExam.settings")
from django import setup

setup()

from ModelApp.models import Students

student = Students.objects.get(pk=1)
for test_result in student.test_results.all():
    print(
        student.class_fk.name,
        student.name,
        test_result.test.name,
        test_result.score,
    )

from django.db.models import Avg, Max, Min, Sum

result = Students.objects.values(
    "class_fk__name",
    "test_results__test__name",
).annotate(
    sum_score=Sum("test_results__score"),
    avg_score=Avg("test_results__score"),
    min_score=Min("test_results__score"),
    max_score=Max("test_results__score"),
)
for row in result:
    print(
        f"クラス: {row['class_fk__name']} | "
        f"テスト: {row['test_results__test__name']} | "
        f"合計: {row['sum_score']} | "
        f"平均: {row['avg_score']} | "
        f"最低: {row['min_score']} | "
        f"最高: {row['max_score']}",
    )
