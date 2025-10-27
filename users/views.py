# # from django.shortcuts import render, redirect
# # from django.contrib import messages

# # from admins.models import Subject
# # from .models import Student, Course, SubjectFee
# # from .forms import StudentRegistrationForm
# # from users import models

# # # Base Template View
# # def base(request):
# #     return render(request, 'base.html')

# # # Student Registration
# # def register_student(request):
# #     if request.method == 'POST':
# #         form = StudentRegistrationForm(request.POST)
# #         if form.is_valid():
# #             roll_number = form.cleaned_data['roll_number']
# #             if Student.objects.filter(roll_number=roll_number).exists():
# #                 messages.error(request, "Student with this roll number already exists.")
# #                 return redirect('register_student')

# #             form.save()
# #             messages.success(request, "Registration successful. Please login.")
# #             return redirect('login_student')
# #     else:
# #         form = StudentRegistrationForm()
    
# #     return render(request, 'studentregistration.html', {'form': form})

# # # Student Login
# # from django.contrib.auth import authenticate, login
# # from django.contrib import messages
# # from django.shortcuts import redirect, render

# # from django.shortcuts import render, redirect
# # from django.contrib import messages
# # from django.contrib.auth import authenticate, login
# # from .models import Student
# # from django.shortcuts import render, redirect
# # from django.contrib import messages
# # from .models import Student

# # from django.shortcuts import render, redirect
# # from django.contrib import messages
# # from .models import Student

# # def login_student(request):
# #     if request.method == 'POST':
# #         roll_number = request.POST.get('roll_number')
# #         password = request.POST.get('password')

# #         try:
# #             # Get the student with the given roll number
# #             student = Student.objects.get(roll_number=roll_number)
# #         except Student.DoesNotExist:
# #             messages.error(request, "Invalid roll number.")
# #             return redirect('login_student')

# #         # Check password using the model method
# #         if student.check_password(password):
# #             # Login successful
# #             request.session['student_id'] = student.id  # optional custom session
# #             messages.success(request, f"Welcome {student.name}!")
# #             return redirect('fees_page')
# #         else:
# #             messages.error(request, "Invalid password.")
# #             return redirect('login_student')

# #     return render(request, 'studentlogin.html')



# # from django.shortcuts import render, redirect
# # from .models import Student, Course, Subject, SubjectFee
# # from django.shortcuts import render, redirect
# # from django.contrib import messages
# # from .models import Student, Course, Subject, SubjectFee, FeePayment

# # def fees_page(request):
# #     # Get logged-in student from session
# #     student_id = request.session.get('student_id')
# #     if not student_id:
# #         messages.error(request, "Please login first.")
# #         return redirect('login_student')  # Adjust your login URL name

# #     try:
# #         student = Student.objects.get(id=student_id)
# #     except Student.DoesNotExist:
# #         messages.error(request, "Student not found.")
# #         return redirect('login_student')

# #     # Selected course, year, semester from GET params or student data
# #     selected_course = student.course
# #     selected_year = int(request.GET.get('year', student.year))
# #     selected_semester = int(request.GET.get('semester', student.semester))

# #     # Fetch subjects and fees for this course & year
# #     subjects = Subject.objects.filter(course=selected_course)
# #     fee_data = SubjectFee.objects.filter(
# #         subject__in=subjects,
# #         year=selected_year,
# #         semester=selected_semester
# #     ).select_related('subject')

# #     # Calculate total fee, amount paid, and due
# #     total_fee = sum(f.amount for f in fee_data)
# #     total_paid = FeePayment.objects.filter(
# #         student=student,
# #         payment_date__year=None  # Optional: filter by year/semester if needed
# #     ).aggregate(total=models.Sum('paid_amount'))['total'] or 0
# #     due = total_fee - total_paid

# #     # Lists for dropdowns in template
# #     year_list = [1, 2, 3, 4]
# #     semester_list = list(range(1, 9))

# #     context = {
# #         'student': student,
# #         'courses': Course.objects.all(),
# #         'selected_course': selected_course,
# #         'selected_year': selected_year,
# #         'selected_semester': selected_semester,
# #         'fee_data': fee_data,
# #         'total_fee': total_fee,
# #         'total_paid': total_paid,
# #         'due': due,
# #         'year_list': year_list,
# #         'semester_list': semester_list,
# #     }

# #     return render(request, 'fees_page.html', context)




# # from django.shortcuts import render, redirect
# # from django.db.models import Sum
# # from django.conf import settings
# # import razorpay
# # from admins.models import SubjectFee  # ✅ use the new SubjectFee
# # from users.models import Student, Course, Subject, FeePayment


# # from users.models import Student, Course, Subject, SubjectFee, FeePayment

# # # Initialize Razorpay client globally
# # client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))


# # def calculate_total_fee(student, year, semester):
# #     """
# #     Calculate total fee for a student based on their course, year, and semester.
# #     """
# #     subjects = Subject.objects.filter(course=student.course)
# #     total_fee_data = SubjectFee.objects.filter(
# #         subject__in=subjects,
# #         year=year,
# #         semester=semester
# #     ).aggregate(total=Sum('amount'))
# #     return total_fee_data['total'] or 0


# # def calculate_total_paid(student):
# #     """
# #     Calculate total amount paid by a student.
# #     """
# #     total_paid = FeePayment.objects.filter(student=student).aggregate(total=Sum('paid_amount'))['total'] or 0
# #     return total_paid

# # from django.shortcuts import render
# # from django.contrib.auth.decorators import login_required
# # from users.models import Student, FeePayment
# # from admins.models import SubjectFee   # ✅ now coming from admins

# # def fees_page(request):
# #     student = Student.objects.get(user=request.user)

# #     # Get year & semester from URL query params (?year=..&semester=..)
# #     year = request.GET.get("year")
# #     semester = request.GET.get("semester")

# #     # Default to student’s current year/semester if not passed
# #     if not year:
# #         year = student.year
# #     if not semester:
# #         semester = student.semester

# #     # Fetch fee records for that course/year/semester
# #     fee_data = SubjectFee.objects.filter(
# #         subject__course=student.course,
# #         year=year,
# #         semester=semester
# #     )

# #     total_fee = sum(fee.amount for fee in fee_data)

# #     # Get student’s payments
# #     payments = FeePayment.objects.filter(student=student)
# #     total_paid = sum(p.amount for p in payments)
# #     due = total_fee - total_paid

# #     context = {
# #         "student": student,
# #         "fee_data": fee_data,
# #         "total_fee": total_fee,
# #         "payments": payments,
# #         "total_paid": total_paid,
# #         "due": due,
# #         "year": year,
# #         "semester": semester,
# #     }
# #     return render(request, "fees_page.html", context)

# from django.shortcuts import render, redirect
# from django.contrib import messages
# from django.db.models import Sum
# from django.conf import settings
# import razorpay

# from admins.models import SubjectFee, Subject
# from .models import Student, Course, FeePayment

# # Initialize Razorpay client globally
# client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))


# # -------------------------------
# # Base Template View
# # -------------------------------
# def base(request):
#     return render(request, 'base.html')


# # -------------------------------
# # Student Registration
# # -------------------------------
# from .forms import StudentRegistrationForm

# def register_student(request):
#     if request.method == 'POST':
#         form = StudentRegistrationForm(request.POST)
#         if form.is_valid():
#             roll_number = form.cleaned_data['roll_number']
#             if Student.objects.filter(roll_number=roll_number).exists():
#                 messages.error(request, "Student with this roll number already exists.")
#                 return redirect('register_student')

#             form.save()
#             messages.success(request, "Registration successful. Please login.")
#             return redirect('login_student')
#     else:
#         form = StudentRegistrationForm()
    
#     return render(request, 'studentregistration.html', {'form': form})


# # -------------------------------
# # Student Login
# # -------------------------------
# def login_student(request):
#     if request.method == 'POST':
#         roll_number = request.POST.get('roll_number')
#         password = request.POST.get('password')

#         try:
#             student = Student.objects.get(roll_number=roll_number)
#         except Student.DoesNotExist:
#             messages.error(request, "Invalid roll number.")
#             return redirect('login_student')

#         if student.check_password(password):  # ensure your Student model has check_password
#             request.session['student_id'] = student.id
#             messages.success(request, f"Welcome {student.name}!")
#             return redirect('fees_page')
#         else:
#             messages.error(request, "Invalid password.")
#             return redirect('login_student')

#     return render(request, 'studentlogin.html')


# from django.shortcuts import render, redirect
# from django.contrib import messages
# from django.db.models import Sum
# from users.models import Student, Course, Subject, FeePayment

# # -------------------------------
# # Fees Page View
# # -------------------------------
# def fees_page(request):
#     student_id = request.session.get('student_id')
#     if not student_id:
#         messages.error(request, "Please login first.")
#         return redirect('login_student')

#     try:
#         student = Student.objects.get(id=student_id)
#     except Student.DoesNotExist:
#         messages.error(request, "Student not found.")
#         return redirect('login_student')

#     # Get year and semester from GET params or default to student's current
#     selected_year = int(request.GET.get('year', student.year))
#     selected_semester = int(request.GET.get('semester', student.semester))
#     selected_course = student.course

#     # -------------------------------
#     # Fetch SubjectFee for student's course, year, semester
#     # -------------------------------
#     fee_data = SubjectFee.objects.filter(
#         subject__course=selected_course,
#         year=selected_year,
#         semester=selected_semester
#     ).select_related('subject')

#     # Debug prints to check what is fetched
#     print("=== Debug Fees Page ===")
#     print("Student:", student.name, "Course:", selected_course.name)
#     print("Selected Year:", selected_year, "Selected Semester:", selected_semester)
#     print("Fetched Subject Fees:")
#     for f in fee_data:
#         print(f"Subject: {f.subject.name}, Amount: {f.amount}")

#     # Calculate totals
#     total_fee = sum(f.amount for f in fee_data)
#     total_paid = FeePayment.objects.filter(student=student).aggregate(total=Sum('paid_amount'))['total'] or 0
#     due = total_fee - total_paid

#     # Year and Semester dropdowns
#     year_list = [1, 2, 3, 4]
#     semester_list = list(range(1, 9))

#     context = {
#         'student': student,
#         'courses': Course.objects.all(),
#         'selected_course': selected_course,
#         'selected_year': selected_year,
#         'selected_semester': selected_semester,
#         'fee_data': fee_data,
#         'total_fee': total_fee,
#         'total_paid': total_paid,
#         'due': due,
#         'year_list': year_list,
#         'semester_list': semester_list,
#     }

#     return render(request, 'fees_page.html', context)





# import logging
# import razorpay
# from django.shortcuts import render, redirect
# from django.conf import settings
# from django.db.models import Sum
# from django.views.decorators.csrf import csrf_exempt
# from .models import Student, Subject, FeePayment

# logger = logging.getLogger(__name__)

# # Razorpay client initialization
# client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))


# def initiate_payment(request):
#     """Start the Razorpay payment process."""
#     student_id = request.session.get('student_id')
#     if not student_id:
#         return redirect('login_student')

#     try:
#         student = Student.objects.get(id=student_id)
#     except Student.DoesNotExist:
#         return redirect('login_student')

#     year = int(request.GET.get('year', student.year or 1))
#     semester = int(request.GET.get('semester', 1))

#     subjects = Subject.objects.filter(course=student.course)
#     fee_data = SubjectFee.objects.filter(subject__in=subjects, year=year, semester=semester)

#     total_fee = fee_data.aggregate(total=Sum('amount'))['total'] or 0
#     total_paid = FeePayment.objects.filter(student=student).aggregate(total=Sum('paid_amount'))['total'] or 0
#     due = total_fee - total_paid

#     if due <= 0:
#         return render(request, 'no_due.html', {'student': student})

#     amount_paise = int(due * 100)  # Convert to paise

#     try:
#         # ✅ No callback_url here — Razorpay rejects it
#         razorpay_order = client.order.create({
#             "amount": amount_paise,
#             "currency": "INR",
#             "payment_capture": 1
#         })
#         logger.info(f"Razorpay order created: {razorpay_order}")
#     except Exception as e:
#         logger.error(f"Razorpay order creation failed: {e}")
#         return render(request, 'payment_error.html', {
#             'error': f'Payment Initialization Failed: {str(e)}'
#         })


#     context = {

#         'student': student,
#         'due': due,
#         'order_id': razorpay_order['id'],
#         'amount': due * 100,
#         'currency': 'INR',
#         'razorpay_key': settings.RAZORPAY_KEY_ID,
#         'callback_url': settings.PAYMENT_GATEWAY_CALLBACK_URL 

#     }


#     return render(request, "payment_page.html", context)






# # # -----------------------------
# # # Browser callback after payment
# # # -----------------------------
# # @csrf_exempt
# # def payment_success(request):
# #     print("Razorpay POST data:", request.POST)
# #     if request.method != "POST":
# #         return redirect('fees_page')

# #     payment_id = request.POST.get('razorpay_payment_id')
# #     order_id = request.POST.get('razorpay_order_id')
# #     signature = request.POST.get('razorpay_signature')

# #     params_dict = {
# #         'razorpay_order_id': order_id,
# #         'razorpay_payment_id': payment_id,
# #         'razorpay_signature': signature
# #     }

# #     try:
# #         client.utility.verify_payment_signature(params_dict)
# #     except razorpay.errors.SignatureVerificationError:
# #         return render(request, "payment_failed.html")

# #     student_id = request.session.get('student_id')
# #     if not student_id:
# #         return redirect('login_student')

# #     student = Student.objects.get(id=student_id)

# #     # Use year and semester from POST or default values
# #     year = int(request.POST.get('year', 1))
# #     semester = int(request.POST.get('semester', 1))

# #     subjects = Subject.objects.filter(course=student.course)
# #     fee_data = SubjectFee.objects.filter(subject__in=subjects, year=year, semester=semester)
# #     total_fee = fee_data.aggregate(total=Sum('amount'))['total'] or 0
# #     total_paid = FeePayment.objects.filter(student=student, year=year, semester=semester)\
# #                     .aggregate(total=Sum('paid_amount'))['total'] or 0
# #     due = total_fee - total_paid

# #     FeePayment.objects.create(
# #         student=student,
# #         paid_amount=due,
# #         payment_mode='Online',
# #         remarks=f'Razorpay Payment ID: {payment_id}',
# #         year=year,
# #         semester=semester
# #     )

# #     return render(request, "payment_success.html", {
# #         'student': student,
# #         'amount': due,
# #         'payment_id': payment_id,
# #         'year': year,
# #         'semester': semester
# #     })











# import razorpay
# from django.conf import settings
# from django.shortcuts import render, redirect
# from django.views.decorators.csrf import csrf_exempt
# from django.http import HttpResponse, HttpResponseBadRequest

# # # Initialize Razorpay client
# # client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

# # def initiate_payment(request):
# #     """Start Razorpay payment"""
# #     student_id = request.session.get('student_id')
# #     if not student_id:
# #         return redirect('login_student')

# #     # Example: calculate due amount (replace with your logic)
# #     due = 3000  # Amount in rupees
# #     amount_paise = int(due * 100)  # Convert to paise for Razorpay

# #     # Create Razorpay order
# #     try:
# #         razorpay_order = client.order.create({
# #             "amount": amount_paise,
# #             "currency": "INR",
# #             "payment_capture": 1
# #         })
# #     except Exception as e:
# #         return render(request, 'payment_error.html', {'error': str(e)})

# #     context = {
# #         'student': request.session.get('student_data'),  # Or fetch student object
# #         'due': due,                  # For display in rupees
# #         'amount': amount_paise,      # For Razorpay in paise
# #         'currency': 'INR',
# #         'order_id': razorpay_order['id'],
# #         'razorpay_key': settings.RAZORPAY_KEY_ID,
# #         'callback_url': settings.PAYMENT_GATEWAY_CALLBACK_URL
# #     }

# #     return render(request, "payment_page.html", context)
# # users/views.py

# # from django.db.models import Sum
# # from django.shortcuts import render, redirect, get_object_or_404
# # from django.conf import settings
# # from users.models import FeeStructure, Student
# # import razorpay
# # import traceback

# # # ✅ Initialize Razorpay client
# # client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

# # from django.shortcuts import render, redirect, get_object_or_404
# # from django.db.models import Sum
# # from django.contrib import messages
# # from django.conf import settings
# # import traceback
# # import razorpay

# # # Razorpay client
# # client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

# # def initiate_payment(request):
# #     print("🔹 initiate_payment view called")

# #     # ✅ Get student_id from session
# #     student_id = request.session.get("student_id")
# #     print("Session student_id:", student_id)
# #     print("Request GET params:", request.GET)

# #     if not student_id:
# #         print("❌ No student_id in session → redirecting to login")
# #         return redirect("login_student")

# #     # ✅ Fetch student
# #     student = get_object_or_404(Student, id=student_id)
# #     print(
# #         f"Student fetched → Name: {student.name}, Email: {student.email}, "
# #         f"Course: {student.course}, Year: {student.year}, Semester: {getattr(student, 'semester', None)}"
# #     )

# #     # ✅ Get year & semester
# #     try:
# #         year = int(request.GET.get("year", student.year))
# #         semester = int(request.GET.get("semester", getattr(student, "semester", 1)))
# #     except ValueError:
# #         messages.error(request, "Invalid year/semester provided.")
# #         return redirect("fee_dashboard")

# #     # ✅ Prepare fee filter
# #     fee_filter = {"course": student.course, "year": year, "semester": semester}

# #     # ✅ Debug: print all matched fee rows
# #     matched_fees = FeeStructure.objects.filter(**fee_filter)
# #     if not matched_fees.exists():
# #         print(f"⚠️ No FeeStructure rows found for filter → {fee_filter}")
# #     else:
# #         print(f"✅ Matched FeeStructure rows for {fee_filter}:")
# #         for fee in matched_fees:
# #             print(f"   • Fee Type: {fee.feetype}, Amount: {fee.amount}")

# #     # ✅ Calculate total fee
# #     total_fee = matched_fees.aggregate(total=Sum("amount"))["total"] or 0
# #     print(f"Total fee calculated for Year {year}, Semester {semester}: {total_fee}")

# #     # ✅ Calculate due
# #     total_paid = getattr(student, "total_paid", 0)  # make sure this exists in Student model
# #     due = total_fee - total_paid
# #     print("Total paid:", total_paid, "| Due:", due)

# #     # ✅ No pending fee
# #     if due <= 0:
# #         return render(request, "payment_error.html", {
# #             "error_message": "No pending fees for this semester."
# #         })

# #     if due < 1:
# #         return render(request, "payment_error.html", {
# #             "error_message": "Minimum payment amount must be ₹1."
# #         })

# #     # ✅ Convert to paise
# #     amount_paise = int(due * 100)
# #     print("Amount in paise (for Razorpay):", amount_paise)

# #     # ✅ Create Razorpay order
# #     try:
# #         razorpay_order = client.order.create({
# #             "amount": amount_paise,
# #             "currency": "INR",
# #             "payment_capture": 1,
# #         })
# #         print("✅ Razorpay order created:", razorpay_order["id"])

# #     except razorpay.errors.BadRequestError as e:
# #         print("❌ Razorpay BadRequestError:", e)
# #         print(traceback.format_exc())
# #         return render(request, "payment_error.html", {
# #             "error_message": f"Razorpay Bad Request: {str(e)}"
# #         })

# #     except razorpay.errors.AuthenticationError as e:
# #         print("❌ Razorpay AuthenticationError:", e)
# #         print(traceback.format_exc())
# #         return render(request, "payment_error.html", {
# #             "error_message": "Authentication with Razorpay failed. Please check your API keys."
# #         })

# #     except Exception as e:
# #         print("❌ Razorpay General Exception:", e)
# #         print(traceback.format_exc())
# #         return render(request, "payment_error.html", {
# #             "error_message": f"Payment Initialization Failed: {str(e)}"
# #         })

# #     # ✅ Pass to template
# #     context = {
# #         "student": student,
# #         "year": year,
# #         "semester": semester,
# #         "due": due,
# #         "amount": amount_paise,
# #         "currency": "INR",
# #         "order_id": razorpay_order["id"],
# #         "razorpay_key": settings.RAZORPAY_KEY_ID,
# #         "callback_url": settings.PAYMENT_GATEWAY_CALLBACK_URL,
# #     }

# #     return render(request, "payment_page.html", context)


# from django.shortcuts import render, redirect, get_object_or_404
# from django.http import HttpResponse, HttpResponseBadRequest, FileResponse
# from razorpay.errors import SignatureVerificationError
# from django.views.decorators.csrf import csrf_exempt
# from .models import Student, FeePayment
# from reportlab.pdfgen import canvas
# from reportlab.lib.pagesizes import A4
# import io


# @csrf_exempt
# def payment_success(request):
#     if request.method == "POST":
#         print("=== Razorpay POST data ===")
#         print(request.POST)

#         params_dict = {
#             'razorpay_order_id': request.POST.get('razorpay_order_id'),
#             'razorpay_payment_id': request.POST.get('razorpay_payment_id'),
#             'razorpay_signature': request.POST.get('razorpay_signature')
#         }

#         try:
#             client.utility.verify_payment_signature(params_dict)

#             # ✅ Fetch student properly from hidden field in form
#             student_id = request.POST.get("student_id")
#             student = get_object_or_404(Student, id=student_id)

#             # Save payment in DB
#             payment = FeePayment.objects.create(
#                 student=student,
#                 paid_amount=5000,  # TODO: Replace with actual Razorpay order amount
#                 payment_mode="Razorpay",
#                 order_id=params_dict['razorpay_order_id'],
#                 payment_id=params_dict['razorpay_payment_id'],
#                 status="Success"
#             )

#             return render(request, "payment_success.html", {
#                 "student": student,
#                 "amount": payment.paid_amount,
#                 "payment_id": payment.id
#             })

#         except SignatureVerificationError:
#             return HttpResponseBadRequest("Payment verification failed")

#     return redirect('fees_page')


# def download_receipt(request, payment_id):
#     payment = get_object_or_404(FeePayment, id=payment_id)
#     student = payment.student

#     # Generate PDF in memory
#     buffer = io.BytesIO()
#     p = canvas.Canvas(buffer, pagesize=A4)

#     # Header
#     p.setFont("Helvetica-Bold", 16)
#     p.drawString(200, 800, "Payment Receipt")

#     # Body
#     p.setFont("Helvetica", 12)
#     p.drawString(100, 750, f"Student Name: {student.name}")
#     p.drawString(100, 730, f"Student ID: {student.id}")
#     p.drawString(100, 710, f"Payment ID: {payment.payment_id}")
#     p.drawString(100, 690, f"Order ID: {payment.order_id}")
#     p.drawString(100, 670, f"Amount Paid: ₹{payment.paid_amount}")  # ✅ FIXED
#     p.drawString(100, 650, f"Status: {payment.status}")
#     p.drawString(100, 630, f"Payment Mode: {payment.payment_mode}")
#     p.drawString(100, 610, f"Payment Date: {payment.payment_date}")

#     p.showPage()
#     p.save()

#     buffer.seek(0)
#     return FileResponse(buffer, as_attachment=True, filename="receipt.pdf")





































# # import json
# # from django.http import HttpResponse
# # from django.shortcuts import render, redirect
# # from django.contrib import messages
# # from users.models import Student, Course, Subject
# # from users.forms import StudentRegistrationForm
# # from .models import Student, Subject, FeePayment  
# # from users.models import Student, Course, Subject, SubjectFee, FeePayment

# # # SubjectFee is missing here
# #  # ✅ only what exists in users.models
# #            # ✅ import from admins


# # from users import models
# # from django.contrib.auth.hashers import make_password

# # def register_student(request):
# #     if request.method == 'POST':
# #         form = StudentRegistrationForm(request.POST)
# #         if form.is_valid():
# #             roll_number = form.cleaned_data['roll_number']
# #             if Student.objects.filter(roll_number=roll_number).exists():
# #                 messages.error(request, "Student with this roll number already exists.")
# #                 return redirect('register')

# #             student = form.save(commit=False)
# #             student.password = make_password(form.cleaned_data['password'])  # 🔑 hash password
# #             student.save()

# #             messages.success(request, "Registration successful. Please login.")
# #             return redirect('login_student')
# #     else:
# #         form = StudentRegistrationForm()
# #     return render(request, 'studentregistration.html', {'form': form})


# # from django.contrib.auth.hashers import check_password

# # from django.contrib.auth import authenticate, login
# # from django.shortcuts import render, redirect
# # from django.contrib import messages
# # from users.models import Student

# # def login_student(request):
# #     if request.method == 'POST':
# #         roll_number = request.POST.get('roll_number')
# #         password = request.POST.get('password')

# #         try:
# #             # Find the student first
# #             student = Student.objects.get(roll_number=roll_number)
# #             user = student.user  # linked Django User

# #             # Authenticate via Django's built-in system
# #             user = authenticate(request, username=user.username, password=password)
# #             if user is not None:
# #                 login(request, user)  # log the user in
# #                 request.session['student_id'] = student.id  # store student id
# #                 return redirect('fees_page')
# #             else:
# #                 messages.error(request, "Invalid credentials.")

# #         except Student.DoesNotExist:
# #             messages.error(request, "Invalid credentials.")

# #         return redirect('login_student')

# #     return render(request, 'studentlogin.html')



# # from django.shortcuts import render, redirect
# # from django.contrib.auth.decorators import login_required
# # from django.db.models import Sum
# # from users.models import Student, FeePayment
# # from admins.models import SubjectFee

# # @login_required
# # def fees_page(request):
# #     # Get student linked to the logged-in user
# #     try:
# #         student = request.user.student_profile
# #     except Student.DoesNotExist:
# #         return redirect("login_student")

# #     # Get year & semester from query params (?year=..&semester=..)
# #     year = request.GET.get("year") or student.year
# #     semester = request.GET.get("semester") or student.semester

# #     # Fetch fee records for this course/year/semester
# #     fee_data = SubjectFee.objects.filter(
# #         subject__course=student.course,
# #         year=year,
# #         semester=semester
# #     )

# #     total_fee = fee_data.aggregate(total=Sum("amount"))["total"] or 0

# #     # Get student’s payments
# #     payments = FeePayment.objects.filter(student=student)
# #     total_paid = payments.aggregate(total=Sum("amount"))["total"] or 0

# #     due = total_fee - total_paid

# #     context = {
# #         "student": student,
# #         "fee_data": fee_data,
# #         "total_fee": total_fee,
# #         "payments": payments,
# #         "total_paid": total_paid,
# #         "due": due,
# #         "year": year,
# #         "semester": semester,
# #     }
# #     return render(request, "fees_page.html", context)





# users/views.py
import logging
import io

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Sum
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponseBadRequest, FileResponse

import razorpay
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4

from .models import Student, Course, Subject, FeePayment
from admins.models import SubjectFee
from .forms import StudentRegistrationForm

logger = logging.getLogger(__name__)

# Initialize Razorpay client
client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))


# -------------------------------
# Base template
# -------------------------------
def base(request):
    return render(request, 'base.html')


# -------------------------------
# Student registration
# -------------------------------
def register_student(request):
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            roll_number = form.cleaned_data['roll_number']
            if Student.objects.filter(roll_number=roll_number).exists():
                messages.error(request, "Student with this roll number already exists.")
                return redirect('register_student')
            form.save()
            messages.success(request, "Registration successful. Please login.")
            return redirect('login_student')
    else:
        form = StudentRegistrationForm()
    return render(request, 'studentregistration.html', {'form': form})


# -------------------------------
# Student login
# -------------------------------
def login_student(request):
    if request.method == 'POST':
        roll_number = request.POST.get('roll_number')
        password = request.POST.get('password')

        try:
            student = Student.objects.get(roll_number=roll_number)
        except Student.DoesNotExist:
            messages.error(request, "Invalid roll number.")
            return redirect('login_student')

        # Ensure Student model implements check_password or change to your auth flow
        if student.check_password(password):
            request.session['student_id'] = student.id
            messages.success(request, f"Welcome {student.name}!")
            return redirect('fees_page')
        else:
            messages.error(request, "Invalid password.")
            return redirect('login_student')

    return render(request, 'studentlogin.html')


# -------------------------------
# Fees page
# -------------------------------
def fees_page(request):
    student_id = request.session.get('student_id')
    if not student_id:
        messages.error(request, "Please login first.")
        return redirect('login_student')

    student = get_object_or_404(Student, id=student_id)

    # Get year & semester (defaults from student)
    selected_year = int(request.GET.get('year', getattr(student, 'year', 1)))
    selected_semester = int(request.GET.get('semester', getattr(student, 'semester', 1)))
    selected_course = student.course

    # Fetch SubjectFee rows
    fee_data = SubjectFee.objects.filter(
        subject__course=selected_course,
        year=selected_year,
        semester=selected_semester
    ).select_related('subject')

    total_fee = sum(f.amount for f in fee_data)
    total_paid = FeePayment.objects.filter(student=student).aggregate(total=Sum('paid_amount'))['total'] or 0
    due = total_fee - total_paid

    context = {
        'student': student,
        'courses': Course.objects.all(),
        'selected_course': selected_course,
        'selected_year': selected_year,
        'selected_semester': selected_semester,
        'fee_data': fee_data,
        'total_fee': total_fee,
        'total_paid': total_paid,
        'due': due,
        'year_list': [1, 2, 3, 4],
        'semester_list': list(range(1, 9)),
    }
    return render(request, 'fees_page.html', context)


# -------------------------------
# Initiate Razorpay payment
# -------------------------------
def initiate_payment(request):
    student_id = request.session.get('student_id')
    if not student_id:
        return redirect('login_student')

    student = get_object_or_404(Student, id=student_id)

    # Read year/semester from GET or student defaults
    year = int(request.GET.get('year', getattr(student, 'year', 1)))
    semester = int(request.GET.get('semester', getattr(student, 'semester', 1)))

    fee_data = SubjectFee.objects.filter(   
        subject__course=student.course,
        year=year,
        semester=semester
    )

    total_fee = sum(f.amount for f in fee_data)
    total_paid = FeePayment.objects.filter(student=student).aggregate(total=Sum('paid_amount'))['total'] or 0
    due = total_fee - total_paid

    if due <= 0:
        return render(request, 'no_due.html', {'student': student})

    # Convert to paise for Razorpay
    amount_paise = int(due * 100)

    try:
        razorpay_order = client.order.create({
            "amount": amount_paise,
            "currency": "INR",
            "payment_capture": 1
        })
        logger.info("Razorpay order created: %s", razorpay_order.get('id'))
    except Exception as e:
        logger.exception("Razorpay order creation failed")
        return render(request, 'payment_error.html', {'error': str(e)})

    context = {
        'student': student,
        'due': due,                   # rupees (for display)
        'amount': amount_paise,       # paise (for Razorpay)
        'currency': 'INR',
        'order_id': razorpay_order['id'],
        'razorpay_key': settings.RAZORPAY_KEY_ID,
        'callback_url': settings.PAYMENT_GATEWAY_CALLBACK_URL,
        'year': year,
        'semester': semester,
    }
    return render(request, "payment_page.html", context)


# -------------------------------
# Razorpay payment success callback (POST from client)
# -------------------------------
@csrf_exempt
def payment_success(request):
    if request.method == "POST":
        logger.info("Razorpay POST received: %s", request.POST.dict())

        params_dict = {
            'razorpay_order_id': request.POST.get('razorpay_order_id'),
            'razorpay_payment_id': request.POST.get('razorpay_payment_id'),
            'razorpay_signature': request.POST.get('razorpay_signature')
        }

        # Verify signature
        try:
            client.utility.verify_payment_signature(params_dict)
        except Exception as e:
            logger.exception("Signature verification failed")
            return HttpResponseBadRequest("Payment verification failed")

        # Get student id posted from frontend
        student_id = request.POST.get("student_id")
        if not student_id:
            logger.error("Missing student_id in POST")
            return HttpResponseBadRequest("Missing student_id")

        student = get_object_or_404(Student, id=student_id)

        # Determine paid amount (prefer posted amount in paise)
        posted_amount = request.POST.get("amount")  # paise
        try:
            paid_amount_rupees = float(int(posted_amount) / 100.0) if posted_amount else 0.0
        except Exception:
            paid_amount_rupees = float(posted_amount or 0.0)

        # Save payment
        payment = FeePayment.objects.create(
            student=student,
            paid_amount=paid_amount_rupees,
            payment_mode="Razorpay",
            order_id=params_dict['razorpay_order_id'],
            payment_id=params_dict['razorpay_payment_id'],
            status="Success"
        )

        logger.info("Payment recorded id=%s amount=%s", payment.id, payment.paid_amount)

        return render(request, "payment_success.html", {
            "student": student,
            "amount": payment.paid_amount,
            "payment_id": payment.id
        })

    return redirect('fees_page')


# -------------------------------
# Download receipt PDF
# -------------------------------
def download_receipt(request, payment_id):
    payment = get_object_or_404(FeePayment, id=payment_id)
    student = payment.student

    buffer = io.BytesIO()
    p = canvas.Canvas(buffer, pagesize=A4)

    p.setFont("Helvetica-Bold", 16)
    p.drawString(200, 800, "Payment Receipt")

    p.setFont("Helvetica", 12)
    p.drawString(100, 750, f"Student Name: {student.name}")
    p.drawString(100, 730, f"Student ID: {student.id}")
    p.drawString(100, 710, f"Payment ID: {payment.payment_id}")
    p.drawString(100, 690, f"Order ID: {payment.order_id}")
    p.drawString(100, 670, f"Amount Paid: ₹{payment.paid_amount}")
    p.drawString(100, 650, f"Status: {payment.status}")
    p.drawString(100, 630, f"Payment Mode: {payment.payment_mode}")
    p.drawString(100, 610, f"Payment Date: {payment.payment_date}")

    p.showPage()
    p.save()

    buffer.seek(0)
    return FileResponse(buffer, as_attachment=True, filename="receipt.pdf")
