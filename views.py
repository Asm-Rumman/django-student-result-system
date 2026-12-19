from decimal import Decimal

from django.shortcuts import get_object_or_404, render

from .models import Student


def calculate_gpa(marks):
    """Credit-weighted GPA. Any F grade means the student has failed."""
    total_credit = sum(m.subject.credit for m in marks)
    if not total_credit:
        return Decimal("0.00"), False
    weighted = sum(m.point * m.subject.credit for m in marks)
    passed = all(m.letter != "F" for m in marks)
    return (weighted / total_credit).quantize(Decimal("0.01")), passed


def student_list(request):
    return render(request, "results/list.html", {"students": Student.objects.all()})


def result_sheet(request, roll):
    student = get_object_or_404(Student, roll=roll)
    marks = list(student.marks.select_related("subject"))
    gpa, passed = calculate_gpa(marks)
    return render(request, "results/sheet.html", {"student": student, "marks": marks, "gpa": gpa, "passed": passed})
