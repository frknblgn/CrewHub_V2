from django.db import models


class QuoteRequest(models.Model):
    STAFF_COUNT_CHOICES = [
        ("1-5", "1–5 Kişi"),
        ("5-10", "5–10 Kişi"),
        ("10+", "10+ Kişi"),
    ]

    full_name = models.CharField(max_length=255, verbose_name="Ad Soyad")
    company_name = models.CharField(max_length=255, verbose_name="Şirket Adı")
    email = models.EmailField(verbose_name="E-posta")
    phone = models.CharField(max_length=30, verbose_name="Telefon")
    event_date = models.CharField(max_length=120, verbose_name="Etkinlik Tarihi")
    staff_count = models.CharField(
        max_length=10,
        choices=STAFF_COUNT_CHOICES,
        verbose_name="Personel Sayısı",
    )
    notes = models.TextField(blank=True, verbose_name="Ek Notlar")
    kvkk_consent = models.BooleanField(default=False, verbose_name="KVKK Onayı")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Teklif Talebi"
        verbose_name_plural = "Teklif Talepleri"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.full_name} — {self.company_name} ({self.created_at.strftime('%d.%m.%Y')})"
