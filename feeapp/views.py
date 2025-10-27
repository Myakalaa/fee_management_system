import razorpay
from django.shortcuts import render, redirect
from .models import Payment
from users.models import Student

def payment_success(request):
    if request.method == "POST":
        payment_id = request.POST.get("razorpay_payment_id")
        order_id = request.POST.get("razorpay_order_id")
        signature = request.POST.get("razorpay_signature")

        # Verify payment using Razorpay SDK
        client = razorpay.Client(auth=("RAZORPAY_KEY_ID", "RAZORPAY_KEY_SECRET"))

        params_dict = {
            'razorpay_order_id': order_id,
            'razorpay_payment_id': payment_id,
            'razorpay_signature': signature
        }

        try:
            client.utility.verify_payment_signature(params_dict)
            status = "Success"
        except:
            status = "Failed"

        # Save to database
        Payment.objects.create(
            student=request.user.student,  # Or request.user if linked
            amount=request.session.get('payment_amount'),
            payment_id=payment_id,
            order_id=order_id,
            status=status
        )

        return render(request, "payment_success.html", {"status": status})


from django.shortcuts import render
from .models import Payment

def payment_history(request):
    student = request.user.student  # get logged-in student
    payments = Payment.objects.filter(student=student, status="Success").order_by('-created_at')
    return render(request, "payment_history.html", {"payments": payments})



from django.shortcuts import render
from .models import Payment

def admin_view_payments(request):
    payments = Payment.objects.all().order_by('-created_at')
    return render(request, "payments_home.html", {"payments": payments})

