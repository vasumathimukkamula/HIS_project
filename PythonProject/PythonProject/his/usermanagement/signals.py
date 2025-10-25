from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import EmailMessage
from django.template.loader import render_to_string
from io import BytesIO
from xhtml2pdf import pisa

from usermanagement.models import Citizen
from eligibility_determination.eligibility import is_eligible

@receiver(post_save, sender=Citizen)
def send_eligibility_pdf(sender, instance, created, **kwargs):
    if not created:
        return

    citizen = instance
    plan = instance.plan

    # Check eligibility
    eligible, message = is_eligible(citizen, plan)

    # Render HTML template
    html = render_to_string("benefit_report.html.html", {
        "citizen": citizen,
        "plan": plan,
        "eligible": eligible,
        "message": message,
    })

    # Convert to PDF
    pdf_file = BytesIO()
    pisa_status = pisa.CreatePDF(html, dest=pdf_file)
    if pisa_status.err:
        print("❌ Error generating PDF")
        return

    # Send email
    email = EmailMessage(
        subject=f"Eligibility Report for {plan.name}",
        body="Dear citizen,\n\nPlease find your eligibility report attached.",
        from_email="his@example.com",
        to=[citizen.email],
    )
    email.attach(f"{citizen.name}_eligibility.pdf", pdf_file.getvalue(), "application/pdf")
    email.send()
