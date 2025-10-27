from django.db import models
from users.models import Student  # Assuming you have a Student/User model

class Payment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    amount = models.FloatField()
    payment_id = models.CharField(max_length=100, unique=True)
    order_id = models.CharField(max_length=100)     # Razorpay order ID
    status = models.CharField(max_length=20)        # 'Success' or 'Failed'
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.name} - {self.payment_id} - {self.status}"
