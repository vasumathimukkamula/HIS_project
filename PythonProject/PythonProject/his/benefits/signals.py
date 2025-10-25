from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import EmailMessage
from django.template.loader import render_to_string
from io import BytesIO
from xhtml2pdf import pisa

from usermanagement.models import Citizen
from .models import Benefit

def calculate_benefit(citizen):
    income = citizen.income
    children = citizen.children_count

    amount = 0
    description = "Not eligible for benefit."

    if income <= 5000:
        amount = 125
        description = "Income ≤ $5000"
    elif 5001 <= income <= 7000:
        amount = 100
        description = "Income between $5001–$7000"
    elif 7001 <= income <= 10000:
        amount = 75
        description = "Income between $7001–$10000"

    if children == 1 and income <= 10000:
        amount += 25
        description += ", plus $25 for 1 child"
    elif children >= 2 and income <= 10000:
        amount += 50
        description += ", plus $50 for 2+ children"

    return amount, description


@receiver(post_save, sender=Citizen)
def assign_benefit_and_send_pdf(sender, instance, created, **kwargs):
    if not created:
        return

    amount, description = calculate_benefit(instance)

    benefit = Benefit.objects.create(
        citizen=instance,
        amount=amount,
        description=description
    )

    html = render_to_string("benefit_report.html", {
        "citizen": instance,
        "plan": instance.plan,
        "benefit": benefit,
        "message": "Benefit Eligibility Details"
    })

    pdf_file = BytesIO()
    pisa.CreatePDF(html, dest=pdf_file)

    email = EmailMessage(
        subject=f"Benefit Report - {instance.name}",
        body="Attached is your benefit report.",
        from_email="his@example.com",
        to=[instance.email]
    )
    email.attach(f"benefit_{instance.name}.pdf", pdf_file.getvalue(), "application/pdf")
    email.send()
