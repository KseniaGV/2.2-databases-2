from django.urls import path

from orm_migrations.school.views import students_list

urlpatterns = [
    path('', students_list, name='students'),
]
