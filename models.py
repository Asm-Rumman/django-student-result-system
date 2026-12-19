from decimal import Decimal

from django.db import models

# Grade scale used in Bangladesh university/college style results: (min marks, letter, grade point)
GRADE_SCALE = [
    (80, "A+", Decimal("4.00")),
    (75, "A", Decimal("3.75")),
    (70, "A-", Decimal("3.50")),
    (65, "B+", Decimal("3.25")),
    (60, "B", Decimal("3.00")),
    (55, "B-", Decimal("2.75")),
    (50, "C+", Decimal("2.50")),
    (45, "C", Decimal("2.25")),
    (40, "D", Decimal("2.00")),
    (0, "F", Decimal("0.00")),
]


def grade_for(marks):
    """Return (letter, grade_point) for a marks value out of 100."""
    for minimum, letter, point in GRADE_SCALE:
        if marks >= minimum:
            return letter, point


class Student(models.Model):
    roll = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=120)

    def __str__(self):
        return f"{self.roll} - {self.name}"


class Subject(models.Model):
    code = models.CharField(max_length=20, unique=True)
    title = models.CharField(max_length=120)
    credit = models.DecimalField(max_digits=3, decimal_places=1, default=3)

    def __str__(self):
        return f"{self.code} {self.title}"


class Mark(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="marks")
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    marks = models.PositiveSmallIntegerField(help_text="Out of 100")

    class Meta:
        unique_together = ("student", "subject")

    @property
    def letter(self):
        return grade_for(self.marks)[0]

    @property
    def point(self):
        return grade_for(self.marks)[1]
