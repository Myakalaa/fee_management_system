from django.shortcuts import render, redirect
from .forms import CourseForm, SubjectForm, SubjectFeeForm
from users.models import Course, Subject
from admins.models import SubjectFee

def admin_home(request):
    if not request.session.get('admin_logged_in'):
        return redirect('admin_login')
    return render(request, 'adminhome.html')


# def add_course(request):
#     if not request.session.get('admin_logged_in'):
#         return redirect('admin_login')

#     form = CourseForm(request.POST or None)
#     if request.method == 'POST' and form.is_valid():
#         form.save()
#         return redirect('admin_home')
#     return render(request, 'admin_add_course.html', {'form': form})


# def add_subject(request):
#     if not request.session.get('admin_logged_in'):
#         return redirect('admin_login')

#     form = SubjectForm(request.POST or None)
#     if request.method == 'POST' and form.is_valid():
#         form.save()
#         return redirect('admin_home')
#     return render(request, 'admin_add_subject.html', {'form': form})


# def add_subject_fee(request):
#     if not request.session.get('admin_logged_in'):
#         return redirect('admin_login')

#     form = SubjectFeeForm(request.POST or None)
#     if request.method == 'POST' and form.is_valid():
#         form.save()
#         return redirect('admin_home')
#     return render(request, 'admin_add_subject_fee.html', {'form': form})

def add_course(request):
    if not request.session.get('is_admin', False):  # match the key from admin_login
        return redirect('admin_login')

    form = CourseForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('admin_home')
    return render(request, 'admin_add_course.html', {'form': form})


# from django.shortcuts import render, redirect
# from django.contrib import messages
# from users.models import Subject, Course
# from .forms import SubjectForm

# def add_subject(request):
#     if request.method == "POST":
#         form = SubjectForm(request.POST)
#         if form.is_valid():
#             form.save()
#             messages.success(request, "Subject added successfully.")
#             return redirect('add_subject')
#     else:
#         form = SubjectForm()
    
#     return render(request, "admin_add_subject.html", {'form': form})

from django.shortcuts import render, redirect
from django.contrib import messages
from users.models import Subject
from admins.models import Course
from django import forms



def add_subject(request):
    if request.method == "POST":
        form = SubjectForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Subject added successfully!")
            return redirect('admin_add_subject')  # or any page you want
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = SubjectForm()
    
    context = {'form': form}
    return render(request, 'admin_add_subject.html', context)





from django.shortcuts import render, redirect
from django.contrib import messages
from admins.forms import SubjectFeeForm
from users.models import Subject

def add_subject_fee(request):
    if not request.session.get('is_admin', False):
        return redirect('admin_login')

    if request.method == 'POST':
        form = SubjectFeeForm(request.POST)
        if form.is_valid():
            form.save()  # ForeignKey handled correctly via ModelChoiceField
            messages.success(request, "Subject fee added successfully!")
            return redirect('admin_home')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = SubjectFeeForm()
        # Ensure dropdown shows Subject instances
        form.fields['subject'].queryset = Subject.objects.all().order_by('course__name', 'name')

    return render(request, 'admin_add_subject_fee.html', {'form': form})


from django.conf import settings
from django.shortcuts import render, redirect
from django.contrib import messages

# Admin login view
def admin_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Match with default admin credentials in settings.py
        if username == settings.ADMIN_USERNAME and password == settings.ADMIN_PASSWORD:
            request.session['is_admin'] = True  # Set session
            return redirect('admin_home')
        else:
            messages.error(request, 'Invalid admin credentials.')

    return render(request, 'adminlogin.html')

# Admin home view
def admin_home(request):
    if not request.session.get('is_admin'):
        return redirect('admin_login')
    return render(request, 'adminhome.html')

# Admin logout view
def admin_logout(request):
    request.session.flush()  # Clear all session data
    return redirect('admin_login')


