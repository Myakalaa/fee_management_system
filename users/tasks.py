from celery import shared_task
from .models import FeePayment
from django.core.mail import EmailMessage
from reportlab.pdfgen import canvas
import io
import os
from django.conf import settings

@shared_task
def generate_pdf_receipt(payment_id):
    payment = FeePayment.objects.get(id=payment_id)
    student = payment.student

    buffer = io.BytesIO()
    p = canvas.Canvas(buffer, pagesize=(595, 842))  # A4 size

    p.setFont("Helvetica-Bold", 16)
    p.drawString(200, 800, "Payment Receipt")
    p.setFont("Helvetica", 12)
    p.drawString(100, 750, f"Student Name: {student.name}")
    p.drawString(100, 730, f"Payment ID: {payment.payment_id}")
    p.drawString(100, 710, f"Order ID: {payment.order_id}")
    p.drawString(100, 690, f"Amount Paid: ₹{payment.paid_amount}")
    p.drawString(100, 670, f"Status: {payment.status}")
    p.drawString(100, 650, f"Payment Mode: {payment.payment_mode}")
    p.drawString(100, 630, f"Payment Date: {payment.payment_date}")

    p.showPage()
    p.save()
    buffer.seek(0)

    # Save PDF to media/receipts
    receipts_dir = os.path.join(settings.MEDIA_ROOT, "receipts")
    os.makedirs(receipts_dir, exist_ok=True)
    pdf_path = os.path.join(receipts_dir, f"receipt_{payment.id}.pdf")
    with open(pdf_path, "wb") as f:
        f.write(buffer.getbuffer())

    return pdf_path


@shared_task
def send_payment_email(payment_id):
    payment = FeePayment.objects.get(id=payment_id)
    student = payment.student

    pdf_path = generate_pdf_receipt(payment_id)

    email = EmailMessage(
        subject="Fee Payment Receipt",
        body=f"Hello {student.name},\n\nPlease find attached your payment receipt.",
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[student.email],
    )
    email.attach_file(pdf_path)
    email.send()
    return True
