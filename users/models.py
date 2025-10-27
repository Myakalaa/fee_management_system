from django.db import models
from django.contrib.auth.hashers import make_password, check_password


# -------------------------------
# Course Model
# -------------------------------
class Course(models.Model):
    name = models.CharField(max_length=100, unique=True)
    duration = models.IntegerField(default=4)  # number of years

    def __str__(self):
        return self.name


# -------------------------------
# Student Model
# -------------------------------
class Student(models.Model):
    YEAR_CHOICES = [(i, f"{i} Year") for i in range(1, 5)]
    SEMESTER_CHOICES = [(i, f"Semester {i}") for i in range(1, 9)]

    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="students")
    name = models.CharField(max_length=100)
    roll_number = models.CharField(max_length=50, unique=True)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, blank=True, null=True)
    year = models.IntegerField(choices=YEAR_CHOICES)
    semester = models.IntegerField(choices=SEMESTER_CHOICES, default=1)
    password = models.CharField(max_length=128)  # store hashed password
    total_paid = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def set_password(self, raw_password):
        self.password = make_password(raw_password)

    def check_password(self, raw_password):
        return check_password(raw_password, self.password)

    def __str__(self):
        return f"{self.name} ({self.roll_number})"


# -------------------------------
# Subject Model
# -------------------------------
class Subject(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="subjects")
    name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} ({self.course.name})"


# -------------------------------
# General Fee Structure (per course/year/sem)
# -------------------------------
# class FeeStructure(models.Model):
#     YEAR_CHOICES = [(i, f"{i} Year") for i in range(1, 5)]
#     SEM_CHOICES = [(i, f"Sem {i}") for i in range(1, 9)]

#     course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="fee_structures")
#     year = models.IntegerField(choices=YEAR_CHOICES)
#     semester = models.IntegerField(choices=SEM_CHOICES)
#     fee_type = models.CharField(max_length=50)  # Tuition, Exam, Lab, etc.
#     amount = models.DecimalField(max_digits=10, decimal_places=2)

#     class Meta:
#         unique_together = ("course", "year", "semester", "fee_type")

#     def __str__(self):
#         return f"{self.course.name} - Year {self.year} Sem {self.semester} - {self.fee_type}"


# -------------------------------
# Subject-Specific Fee
# -------------------------------
# class SubjectFee(models.Model):
#     subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name="subject_fees")
#     year = models.IntegerField(choices=[(i, f"{i} Year") for i in range(1, 5)])
#     semester = models.IntegerField(choices=[(i, f"Sem {i}") for i in range(1, 9)])
#     amount = models.DecimalField(max_digits=10, decimal_places=2)

#     class Meta:
#         unique_together = ("subject", "year", "semester")

#     def __str__(self):
#         return f"{self.subject.name} - Year {self.year} Sem {self.semester} - ₹{self.amount}"


# -------------------------------
# Fee Payments by Students
# -------------------------------
# class FeePayment(models.Model):
#     student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="payments")
#     paid_amount = models.DecimalField(max_digits=10, decimal_places=2)
#     payment_date = models.DateField(auto_now_add=True)
#     payment_mode = models.CharField(
#         max_length=20,
#         choices=[
#             ("Cash", "Cash"),
#             ("UPI", "UPI"),
#             ("Online", "Online"),
#             ("Cheque", "Cheque"),
#             ("Razorpay", "Razorpay"),
#         ],
#         default="Cash",
#     )
#     remarks = models.TextField(blank=True, null=True)

#     def __str__(self):
#         return f"{self.student.name} - ₹{self.paid_amount} on {self.payment_date}"


class FeePayment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="payments")
    paid_amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateField(auto_now_add=True)
    payment_mode = models.CharField(
        max_length=20,
        choices=[
            ("Cash", "Cash"),
            ("UPI", "UPI"),
            ("Online", "Online"),
            ("Cheque", "Cheque"),
            ("Razorpay", "Razorpay"),
        ],
        default="Cash",
    )
    remarks = models.TextField(blank=True, null=True)

    # 🔹 New fields for Razorpay
    order_id = models.CharField(max_length=100, null=True, blank=True)
    payment_id = models.CharField(max_length=100, null=True, blank=True)
    status = models.CharField(max_length=20, default="Pending")

    def __str__(self):
        return f"{self.student.name} - ₹{self.paid_amount} on {self.payment_date}"

