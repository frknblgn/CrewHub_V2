from django.contrib import admin

from .models import QuoteRequest


@admin.register(QuoteRequest)
class QuoteRequestAdmin(admin.ModelAdmin):
    list_display = [
        "full_name",
        "company_name",
        "email",
        "phone",
        "staff_count",
        "created_at",
    ]
    list_filter = ["staff_count", "created_at"]
    search_fields = ["full_name", "company_name", "email"]
    readonly_fields = ["created_at", "kvkk_consent"]
    ordering = ["-created_at"]

    fieldsets = [
        (
            "İletişim Bilgileri",
            {"fields": ["full_name", "company_name", "email", "phone"]},
        ),
        (
            "Etkinlik Detayları",
            {"fields": ["event_date", "staff_count", "notes"]},
        ),
        (
            "Meta",
            {"fields": ["kvkk_consent", "created_at"]},
        ),
    ]
