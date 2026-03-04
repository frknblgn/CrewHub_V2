import re

from django import forms

from .models import QuoteRequest


class QuoteRequestForm(forms.ModelForm):
    kvkk_consent = forms.BooleanField(
        required=True,
        label=(
            "Kişisel verilerimin CrewHub tarafından işlenmesine, "
            "KVKK kapsamında onay veriyorum."
        ),
        error_messages={
            "required": (
                "Devam etmek için KVKK metnini onaylamanız gerekmektedir."
            )
        },
    )

    class Meta:
        model = QuoteRequest
        fields = [
            "full_name",
            "company_name",
            "email",
            "phone",
            "event_date",
            "staff_count",
            "notes",
            "kvkk_consent",
        ]
        labels = {
            "full_name": "Ad Soyad",
            "company_name": "Şirket / Kurum Adı",
            "email": "E-posta Adresi",
            "phone": "Telefon",
            "event_date": "Etkinlik Tarihi",
            "staff_count": "İhtiyaç Duyulan Personel Sayısı",
            "notes": "Ek Notlar (opsiyonel)",
        }
        widgets = {
            "full_name": forms.TextInput(
                attrs={"placeholder": "Adınız Soyadınız", "autocomplete": "name"}
            ),
            "company_name": forms.TextInput(
                attrs={"placeholder": "Şirketinizin Adı", "autocomplete": "organization"}
            ),
            "email": forms.EmailInput(
                attrs={"placeholder": "ornek@sirketiniz.com", "autocomplete": "email"}
            ),
            "phone": forms.TextInput(
                attrs={"placeholder": "+90 5XX XXX XX XX", "autocomplete": "tel"}
            ),
            "event_date": forms.TextInput(
                attrs={"placeholder": "Örn: 15–17 Mart 2025, TÜYAP"}
            ),
            "notes": forms.Textarea(
                attrs={
                    "placeholder": (
                        "Etkinlik türü, özel gereksinimler, beklentileriniz..."
                    ),
                    "rows": 4,
                }
            ),
        }

    def clean_phone(self):
        """Normalize phone — keep leading + and digits only."""
        phone = self.cleaned_data.get("phone", "")
        cleaned = re.sub(r"[^\d+]", "", phone)
        if len(cleaned.lstrip("+")) < 7:
            raise forms.ValidationError(
                "Geçerli bir telefon numarası giriniz."
            )
        return cleaned
