from django.conf import settings
from django.core.mail import send_mail
from django.shortcuts import redirect, render

from .forms import QuoteRequestForm


def quote_form(request):
    if request.method == "POST":
        form = QuoteRequestForm(request.POST)
        if form.is_valid():
            quote = form.save()

            # Notify admin by email (console in dev, SMTP in production)
            try:
                send_mail(
                    subject=f"[CrewHub] Yeni Teklif Talebi — {quote.company_name}",
                    message=(
                        f"Yeni bir teklif talebi alındı.\n\n"
                        f"Ad Soyad  : {quote.full_name}\n"
                        f"Şirket    : {quote.company_name}\n"
                        f"E-posta   : {quote.email}\n"
                        f"Telefon   : {quote.phone}\n"
                        f"Etkinlik  : {quote.event_date}\n"
                        f"Personel  : {quote.get_staff_count_display()}\n"
                        f"Notlar    : {quote.notes or '—'}\n\n"
                        f"Yönetim Paneli: http://localhost:8000/django-admin/"
                        f"quote/quoterequest/{quote.pk}/change/\n"
                    ),
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[settings.ADMIN_EMAIL],
                    fail_silently=True,
                )
            except Exception:
                pass  # Never block the user if email fails

            return redirect("quote_success")
    else:
        form = QuoteRequestForm()

    return render(request, "quote/quote_form.html", {"form": form})


def quote_success(request):
    return render(request, "quote/quote_success.html")
