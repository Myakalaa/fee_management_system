from django.db import models
from users.models import Course, Subject, Student  # ✅ import only existing models from users


# -------------------------------
# Fee Structure Model (Admin side)
# -------------------------------
class FeeStructure(models.Model):
    YEAR_CHOICES = [
        (1, "1st Year"),
        (2, "2nd Year"),
        (3, "3rd Year"),
    ]
    SEM_CHOICES = [(i, f"Sem {i}") for i in range(1, 7)]

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="admin_feestructures"
    )
    year = models.IntegerField(choices=YEAR_CHOICES)
    semester = models.IntegerField(choices=SEM_CHOICES, default=1)
    fee_type = models.CharField(max_length=50)
    amount = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.course.name} - Year {self.year} Sem {self.semester} - {self.fee_type}"


# -------------------------------
# Subject-Semester Fee Model
# -------------------------------
class SubjectFee(models.Model):
    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name="admin_subject_fees"
    )
    year = models.IntegerField(choices=[(1, '1st Year'), (2, '2nd Year'), (3, '3rd Year')])
    semester = models.IntegerField(choices=[
        (1, 'Sem 1'), (2, 'Sem 2'), (3, 'Sem 3'),
        (4, 'Sem 4'), (5, 'Sem 5'), (6, 'Sem 6')
    ])
    amount = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        unique_together = ('subject', 'year', 'semester')
        verbose_name = "Subject Fee"
        verbose_name_plural = "Subject Fees"

    def __str__(self):
        return f"{self.subject.name} - Year {self.year}, Sem {self.semester} - ₹{self.amount}"


# -------------------------------
# Admin Student (extra info, links to users.Student)
# -------------------------------
class AdminStudent(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE)
    # add admin-specific fields if needed

    def __str__(self):
        return f"Admin Info for {self.student.name}"
