from django.shortcuts import get_object_or_404, render

from .models import Student


def student_list(request, student_id=None):
    students = Student.objects.all().order_by('last_name', 'first_name')
    selected = None

    if student_id:
        selected = get_object_or_404(Student, id=student_id)
    elif students.exists():
        selected = students.first()

    return render(request, 'students/student_list.html', {
        'students': students,
        'selected': selected,
    })