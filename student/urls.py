from django.urls import path
from .views import student_create

app_name = 'student'

urlpatterns = [
    path('student_create/', student_create, name='student_create'),
]