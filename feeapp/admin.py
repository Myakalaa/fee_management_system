from django.contrib import admin
from django.urls import path
from django.shortcuts import render
from .models import Payment

class CustomAdminSite(admin.AdminSite):
    site_header = "College Fee Management Admin"

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('payments_home/', self.admin_view(self.payments_home_view), name='payments_home'),
        ]
        return custom_urls + urls

    def payments_home_view(self, request):
        # Fetch all payments (or filter if needed)
        payments = Payment.objects.all().order_by('-created_at')
        return render(request, "admin/payments_home.html", {"payments": payments})

# Register custom admin site
custom_admin_site = CustomAdminSite(name='custom_admin')
