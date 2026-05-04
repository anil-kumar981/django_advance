from django.shortcuts import render
from .forms import StudentForm
from .models import Student
# Create your views here.
def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'student_success.html')
        else:
            return render(request, 'student_form.html', {'form': form})
    return render(request, 'student_form.html', {'form': StudentForm()})

def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {'students': students})