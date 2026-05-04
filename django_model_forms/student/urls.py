from django.urls import path
from .views import student_create, student_list

app_name = 'student'

urlpatterns = [
    path('student_create/', student_create, name='student_create'),
    path('student_list/', student_list, name='student_list'),
]