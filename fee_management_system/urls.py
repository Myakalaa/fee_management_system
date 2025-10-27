"""
URL configuration for fee_management_system project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from users import views as usr 
from admins import views as views 
from feeapp import views as fee_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',usr.base,),
    path('register/', usr.register_student, name='register'),
    path('login/', usr.login_student, name='login_student'),
    path('fees/', usr.fees_page, name='fees_page'),

    # Optional alias so that /accounts/login/ also works
    path('accounts/login/', usr.login_student, name='login_student_alias'),

    path('add-subject-fee/', views.add_subject_fee, name='add_subject_fee'),
    path('admin-login/', views.admin_login, name='admin_login'),
    path('admin-home/', views.admin_home, name='admin_home'),
    path('admin-logout/', views.admin_logout, name='admin_logout'),
    path('adminhome/add-course/', views.add_course, name='add_course'),
    path('adminhome/add-subject/', views.add_subject, name='admin_add_subject'),

    path('initiate_payment/', usr.initiate_payment, name='initiate_payment'),
    path('payment_success/', usr.payment_success, name='payment_success'),
    path("download_receipt/<int:payment_id>/", usr.download_receipt, name="download_receipt"),
    path('payment_history/', fee_views.payment_history, name='payment_history'),
    path('admin/payments/', fee_views.admin_view_payments, name='admin_view_payments'),
]

