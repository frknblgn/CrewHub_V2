import re

from django.db import models
from modelcluster.fields import ParentalKey
from modelcluster.models import ClusterableModel
from wagtail.models import Page, Orderable
from wagtail.fields import RichTextField
from wagtail.admin.panels import (
    FieldPanel,
    InlinePanel,
    MultiFieldPanel,
    PageChooserPanel,
)
from wagtail.contrib.settings.models import BaseSiteSetting, register_setting


# ---------------------------------------------------------------------------
# Navigation Settings  (Wagtail Settings menu)
# ---------------------------------------------------------------------------

class NavigationItem(Orderable):
    settings = ParentalKey(
        "home.NavigationSettings",
        on_delete=models.CASCADE,
        related_name="nav_items",
    )
    label = models.CharField(max_length=100, verbose_name="Menü Başlığı")
    link_page = models.ForeignKey(
        "wagtailcore.Page",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
        verbose_name="Sayfa (iç bağlantı)",
        help_text="Wagtail sayfası seçin — veya aşağıya dış URL yazın.",
    )
    link_url = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="URL (dış / elle yazılan)",
        help_text="Sayfa seçilmemişse bu URL kullanılır. Örn: /hakkimizda/",
    )
    open_in_new_tab = models.BooleanField(default=False, verbose_name="Yeni sekmede aç")

    panels = [
        FieldPanel("label"),
        PageChooserPanel("link_page"),
        FieldPanel("link_url"),
        FieldPanel("open_in_new_tab"),
    ]

    @property
    def url(self):
        if self.link_page_id:
            return self.link_page.url
        return self.link_url

    def __str__(self):
        return self.label


@register_setting
class NavigationSettings(BaseSiteSetting, ClusterableModel):
    cta_text = models.CharField(max_length=100, default="Teklif Alın", verbose_name="CTA Butonu Metni")
    cta_url  = models.CharField(max_length=255, default="/teklif/",    verbose_name="CTA Butonu URL'si")

    panels = [
        MultiFieldPanel([FieldPanel("cta_text"), FieldPanel("cta_url")], heading="CTA Butonu"),
        InlinePanel("nav_items", label="Menü Öğesi"),
    ]

    class Meta:
        verbose_name = "Navigasyon Ayarları"


# ---------------------------------------------------------------------------
# Inline child models (HomePage)
# ---------------------------------------------------------------------------

class WhyCard(Orderable):
    page = ParentalKey("home.HomePage", on_delete=models.CASCADE, related_name="why_cards")
    icon        = models.CharField(max_length=10, default="✓", help_text="Tek emoji")
    title       = models.CharField(max_length=255)
    description = models.TextField()
    panels = [FieldPanel("icon"), FieldPanel("title"), FieldPanel("description")]
    def __str__(self): return self.title


class ServiceCard(Orderable):
    page = ParentalKey("home.HomePage", on_delete=models.CASCADE, related_name="service_cards")
    icon        = models.CharField(max_length=10, default="⚙", help_text="Tek emoji")
    title       = models.CharField(max_length=255)
    description = models.TextField()
    panels = [FieldPanel("icon"), FieldPanel("title"), FieldPanel("description")]
    def __str__(self): return self.title


class ProcessStep(Orderable):
    page = ParentalKey("home.HomePage", on_delete=models.CASCADE, related_name="process_steps")
    number      = models.PositiveSmallIntegerField(default=1)
    title       = models.CharField(max_length=255)
    description = models.TextField()
    panels = [FieldPanel("number"), FieldPanel("title"), FieldPanel("description")]
    def __str__(self): return f"Adım {self.number}: {self.title}"


class FAQItem(Orderable):
    page = ParentalKey("home.HomePage", on_delete=models.CASCADE, related_name="faq_items")
    question = models.CharField(max_length=500)
    answer   = models.TextField()
    panels = [FieldPanel("question"), FieldPanel("answer")]
    def __str__(self): return self.question[:60]


# ---------------------------------------------------------------------------
# Home Page
# ---------------------------------------------------------------------------

class HomePage(Page):
    hero_image_1 = models.ForeignKey(
        "wagtailimages.Image", null=True, blank=True, on_delete=models.SET_NULL,
        related_name="+", verbose_name="Hero Görsel 1",
        help_text="Carousel'in birinci slaydı. Önerilen boyut: 1920×1080 px.",
    )
    hero_image_2 = models.ForeignKey(
        "wagtailimages.Image", null=True, blank=True, on_delete=models.SET_NULL,
        related_name="+", verbose_name="Hero Görsel 2",
        help_text="Carousel'in ikinci slaydı. Önerilen boyut: 1920×1080 px.",
    )
    hero_title         = models.CharField(max_length=300, default="Markanızı Temsil Edecek Profesyonel Ekip.")
    hero_subtitle      = models.TextField(default="Fuar ve etkinlikleriniz için seçilmiş, eğitimli personel. 48 saat içinde teklif alın.")
    hero_primary_cta   = models.CharField(max_length=100, default="Ücretsiz Teklif Alın")
    hero_secondary_cta = models.CharField(max_length=100, default="Ekibimize Katıl")
    trust_bar          = models.CharField(max_length=255, default="500+ Etkinlik · 48 Saat Yanıt · Türkiye Geneli", help_text="Maddeleri · ile ayırın")
    why_title          = models.CharField(max_length=255, default="Neden CrewHub?")
    services_title     = models.CharField(max_length=255, default="Hizmetlerimiz")
    process_title      = models.CharField(max_length=255, default="Nasıl Çalışır?")
    faq_title          = models.CharField(max_length=255, default="Sık Sorulan Sorular")
    cta_title          = models.CharField(max_length=255, default="Etkinliğiniz için Doğru Ekibi Planlayalım.")
    cta_subtitle       = models.CharField(max_length=255, default="Taahhüt yok. Ücretsiz teklif.")
    cta_button_text    = models.CharField(max_length=100, default="Teklif Alın")
    footer_phone       = models.CharField(max_length=50,  blank=True, default="+90 212 000 00 00")
    footer_email       = models.EmailField(blank=True, default="info@crewhub.com.tr")
    footer_address     = models.TextField(blank=True, default="İstanbul, Türkiye")
    footer_copyright   = models.CharField(max_length=255, blank=True, default="© 2025 CrewHub. Tüm hakları saklıdır.")

    content_panels = Page.content_panels + [
        MultiFieldPanel([
            FieldPanel("hero_image_1"), FieldPanel("hero_image_2"),
            FieldPanel("hero_title"), FieldPanel("hero_subtitle"),
            FieldPanel("hero_primary_cta"), FieldPanel("hero_secondary_cta"), FieldPanel("trust_bar"),
        ], heading="Hero"),
        MultiFieldPanel([FieldPanel("why_title"), InlinePanel("why_cards", label="Kart")], heading="Neden CrewHub?"),
        MultiFieldPanel([FieldPanel("services_title"), InlinePanel("service_cards", label="Hizmet Kartı")], heading="Hizmetlerimiz"),
        MultiFieldPanel([FieldPanel("process_title"), InlinePanel("process_steps", label="Adım")], heading="Nasıl Çalışır?"),
        MultiFieldPanel([FieldPanel("cta_title"), FieldPanel("cta_subtitle"), FieldPanel("cta_button_text")], heading="CTA Bloğu"),
        MultiFieldPanel([FieldPanel("faq_title"), InlinePanel("faq_items", label="SSS Maddesi")], heading="SSS"),
        MultiFieldPanel([
            FieldPanel("footer_phone"), FieldPanel("footer_email"),
            FieldPanel("footer_address"), FieldPanel("footer_copyright"),
        ], heading="Footer"),
    ]

    class Meta:
        verbose_name = "Ana Sayfa"


# ---------------------------------------------------------------------------
# Team Member  (Django admin only)
# ---------------------------------------------------------------------------

class TeamMember(models.Model):
    name      = models.CharField(max_length=255, verbose_name="Ad Soyad")
    role      = models.CharField(max_length=255, verbose_name="Görev / Unvan")
    photo     = models.ImageField(upload_to="team/", blank=True, verbose_name="Fotoğraf")
    bio       = models.TextField(blank=True, verbose_name="Kısa Biyografi")
    order     = models.PositiveSmallIntegerField(default=0, verbose_name="Sıra")
    is_active = models.BooleanField(default=True, verbose_name="Aktif")

    class Meta:
        ordering = ["order", "name"]
        verbose_name = "Ekip Üyesi"
        verbose_name_plural = "Ekip Üyeleri"

    def __str__(self):
        return f"{self.name} — {self.role}"


# ---------------------------------------------------------------------------
# Dynamic Form Builder
# ---------------------------------------------------------------------------

FIELD_TYPE_CHOICES = [
    ("text",      "Kısa Metin"),
    ("email",     "E-posta"),
    ("phone",     "Telefon"),
    ("textarea",  "Uzun Metin"),
    ("select",    "Seçim Listesi"),
    ("checkbox",  "Onay Kutusu"),
    ("date_text", "Tarih (Metin)"),
]


class FormDefinition(models.Model):
    slug = models.SlugField(unique=True, verbose_name="Slug (teknik ad)")
    name = models.CharField(max_length=100, verbose_name="Form Adı")

    class Meta:
        verbose_name = "Form Tanımı"
        verbose_name_plural = "Form Tanımları"

    def __str__(self):
        return self.name

    def get_active_questions(self):
        return self.questions.filter(active=True).order_by("order")


class FormQuestion(models.Model):
    form       = models.ForeignKey(FormDefinition, on_delete=models.CASCADE, related_name="questions", verbose_name="Form")
    name       = models.SlugField(verbose_name="Alan Adı (teknik, benzersiz)", help_text="Örn: full_name, email, phone. Boşluk yok, küçük harf.")
    label      = models.CharField(max_length=255, verbose_name="Etiket (kullanıcıya gösterilen)")
    help_text  = models.CharField(max_length=500, blank=True, verbose_name="Yardım Metni")
    field_type = models.CharField(max_length=20, choices=FIELD_TYPE_CHOICES, verbose_name="Alan Türü")
    required   = models.BooleanField(default=True, verbose_name="Zorunlu")
    order      = models.PositiveSmallIntegerField(default=0, verbose_name="Sıra")
    active     = models.BooleanField(default=True, verbose_name="Aktif")
    options    = models.TextField(
        blank=True,
        verbose_name="Seçenekler",
        help_text="Sadece 'Seçim Listesi' için. Her satıra bir seçenek yazın.",
    )

    class Meta:
        ordering = ["order"]
        unique_together = [["form", "name"]]
        verbose_name = "Form Sorusu"
        verbose_name_plural = "Form Soruları"

    def __str__(self):
        return f"[{self.form.slug}] {self.label}"

    def get_options_list(self):
        return [o.strip() for o in self.options.splitlines() if o.strip()]


class FormSubmission(models.Model):
    form_definition = models.ForeignKey(FormDefinition, on_delete=models.PROTECT, related_name="submissions", verbose_name="Form")
    created_at      = models.DateTimeField(auto_now_add=True, verbose_name="Gönderim Tarihi")
    ip_address      = models.GenericIPAddressField(null=True, blank=True, verbose_name="IP Adresi")

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Form Gönderimi"
        verbose_name_plural = "Form Gönderimleri"

    def __str__(self):
        return f"{self.form_definition.name} — {self.created_at.strftime('%d.%m.%Y %H:%M')}"

    def _get_answer(self, key):
        ans = self.answers.filter(question_name=key).first()
        return ans.value if ans else "—"

    def get_full_name(self):  return self._get_answer("full_name")
    def get_email(self):      return self._get_answer("email")
    def get_phone(self):      return self._get_answer("phone")
    get_full_name.short_description = "Ad Soyad"
    get_email.short_description     = "E-posta"
    get_phone.short_description     = "Telefon"


class FormAnswer(models.Model):
    submission     = models.ForeignKey(FormSubmission, on_delete=models.CASCADE, related_name="answers")
    question_name  = models.CharField(max_length=100)
    question_label = models.CharField(max_length=255)
    value          = models.TextField(blank=True)

    class Meta:
        verbose_name = "Form Cevabı"
        verbose_name_plural = "Form Cevapları"

    def __str__(self):
        return f"{self.question_label}: {self.value[:60]}"


def _process_dynamic_form(request, form_slug):
    """
    Validate POST data for the given form slug.
    Returns (questions, errors, cleaned, submission_or_None).
    Auto-creates FormDefinition if missing.
    """
    form_def, _ = FormDefinition.objects.get_or_create(
        slug=form_slug, defaults={"name": form_slug.replace("-", " ").title()}
    )
    questions = list(form_def.get_active_questions())
    errors = {}
    cleaned = {}

    for q in questions:
        if q.field_type == "checkbox":
            value = "evet" if q.name in request.POST else ""
        else:
            value = request.POST.get(q.name, "").strip()

        if q.required and not value:
            errors[q.name] = "Bu alan zorunludur."
        elif q.field_type == "email" and value:
            if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", value):
                errors[q.name] = "Geçerli bir e-posta adresi girin."

        cleaned[q.name] = value

    if errors:
        return questions, errors, cleaned, None

    ip = request.META.get("REMOTE_ADDR")
    submission = FormSubmission.objects.create(form_definition=form_def, ip_address=ip)
    for q in questions:
        FormAnswer.objects.create(
            submission=submission,
            question_name=q.name,
            question_label=q.label,
            value=cleaned.get(q.name, ""),
        )
    return questions, {}, cleaned, submission


# ---------------------------------------------------------------------------
# Quote Page  — /teklif/
# ---------------------------------------------------------------------------

class QuoteFeature(Orderable):
    page = ParentalKey("home.QuotePage", on_delete=models.CASCADE, related_name="features")
    icon        = models.CharField(max_length=10, default="⚡", help_text="Tek emoji")
    title       = models.CharField(max_length=255, verbose_name="Başlık")
    description = models.TextField(verbose_name="Açıklama")
    panels = [FieldPanel("icon"), FieldPanel("title"), FieldPanel("description")]
    def __str__(self): return self.title


class QuotePage(Page):
    hero_badge         = models.CharField(max_length=100, default="Ücretsiz & Taahhütsüz", verbose_name="Hero Rozet")
    hero_subtitle      = models.TextField(default="Formu doldurun — 48 saat içinde size özel kadro teklifinizi e-posta ile gönderelim.", verbose_name="Hero Alt Başlık")
    sidebar_title      = models.CharField(max_length=255, default="Neden CrewHub?", verbose_name="Yan Panel Başlığı")
    form_title         = models.CharField(max_length=255, default="Teklif Formu", verbose_name="Form Başlığı")
    form_subtitle      = models.CharField(max_length=255, default="Tüm alanlar zorunludur, aksi belirtilmedikçe.", verbose_name="Form Alt Başlık")
    submit_button_text = models.CharField(max_length=100, default="Teklif Talebini Gönder", verbose_name="Gönder Butonu")

    content_panels = Page.content_panels + [
        MultiFieldPanel([FieldPanel("hero_badge"), FieldPanel("hero_subtitle")], heading="Hero"),
        MultiFieldPanel([FieldPanel("sidebar_title"), InlinePanel("features", label="Özellik")], heading="Yan Panel"),
        MultiFieldPanel([FieldPanel("form_title"), FieldPanel("form_subtitle"), FieldPanel("submit_button_text")], heading="Form"),
    ]

    template = "quote/quote_form.html"

    def serve(self, request):
        from django.conf import settings as dj_settings
        from django.core.mail import send_mail
        from django.http import HttpResponseRedirect
        from django.template.response import TemplateResponse

        if request.GET.get("ok") == "1":
            ctx = self.get_context(request)
            ctx["success"] = True
            return TemplateResponse(request, self.template, ctx)

        questions = list(FormDefinition.objects.filter(slug="quote").first().get_active_questions()) \
            if FormDefinition.objects.filter(slug="quote").exists() else []
        errors, cleaned, submission = {}, {}, None

        if request.method == "POST":
            questions, errors, cleaned, submission = _process_dynamic_form(request, "quote")

            if submission:
                try:
                    send_mail(
                        subject=f"[CrewHub] Yeni Teklif Talebi",
                        message="\n".join(f"{a.question_label}: {a.value}" for a in submission.answers.all()),
                        from_email=dj_settings.DEFAULT_FROM_EMAIL,
                        recipient_list=[dj_settings.ADMIN_EMAIL],
                        fail_silently=True,
                    )
                except Exception:
                    pass
                return HttpResponseRedirect(self.url + "?ok=1")

        ctx = self.get_context(request)
        ctx.update({"questions": questions, "form_errors": errors, "form_data": cleaned})
        return TemplateResponse(request, self.template, ctx)

    class Meta:
        verbose_name = "Teklif Sayfası"


# ---------------------------------------------------------------------------
# Join Page  — /ekibimize-katil/
# ---------------------------------------------------------------------------

class PerkItem(Orderable):
    page = ParentalKey("home.JoinPage", on_delete=models.CASCADE, related_name="perks")
    icon        = models.CharField(max_length=10, default="✓", help_text="Tek emoji")
    title       = models.CharField(max_length=255, verbose_name="Başlık")
    description = models.TextField(verbose_name="Açıklama")
    panels = [FieldPanel("icon"), FieldPanel("title"), FieldPanel("description")]
    def __str__(self): return self.title


class JoinPage(Page):
    hero_badge         = models.CharField(max_length=100, default="Aktif Başvurular Açık", verbose_name="Hero Rozet")
    hero_subtitle      = models.TextField(default="Türkiye'nin önde gelen etkinliklerinde görev al. Esnek çalışma saatleri, rekabetçi ücretler ve büyüyen ekip.", verbose_name="Hero Alt Başlık")
    section_title      = models.CharField(max_length=255, default="Neden CrewHub Ekibi?", verbose_name="Bölüm Başlığı")
    form_title         = models.CharField(max_length=255, default="Başvuru Formu", verbose_name="Form Başlığı")
    submit_button_text = models.CharField(max_length=100, default="Başvuruyu Gönder", verbose_name="Gönder Butonu")
    stat_1_num         = models.CharField(max_length=20,  default="500+", verbose_name="İstatistik 1 – Sayı")
    stat_1_label       = models.CharField(max_length=100, default="Etkinlik", verbose_name="İstatistik 1 – Etiket")
    stat_2_num         = models.CharField(max_length=20,  default="48h",  verbose_name="İstatistik 2 – Sayı")
    stat_2_label       = models.CharField(max_length=100, default="Yanıt Süresi", verbose_name="İstatistik 2 – Etiket")
    stat_3_num         = models.CharField(max_length=20,  default="81",   verbose_name="İstatistik 3 – Sayı")
    stat_3_label       = models.CharField(max_length=100, default="İl Geneli", verbose_name="İstatistik 3 – Etiket")

    content_panels = Page.content_panels + [
        MultiFieldPanel([FieldPanel("hero_badge"), FieldPanel("hero_subtitle")], heading="Hero"),
        MultiFieldPanel([FieldPanel("section_title"), InlinePanel("perks", label="Avantaj")], heading="Avantajlar"),
        MultiFieldPanel([FieldPanel("form_title"), FieldPanel("submit_button_text")], heading="Form"),
        MultiFieldPanel([
            FieldPanel("stat_1_num"), FieldPanel("stat_1_label"),
            FieldPanel("stat_2_num"), FieldPanel("stat_2_label"),
            FieldPanel("stat_3_num"), FieldPanel("stat_3_label"),
        ], heading="İstatistikler"),
    ]

    template = "join/join_team.html"

    def serve(self, request):
        from django.http import HttpResponseRedirect
        from django.template.response import TemplateResponse

        if request.GET.get("ok") == "1":
            ctx = self.get_context(request)
            ctx["success"] = True
            return TemplateResponse(request, self.template, ctx)

        questions = list(FormDefinition.objects.filter(slug="join").first().get_active_questions()) \
            if FormDefinition.objects.filter(slug="join").exists() else []
        errors, cleaned = {}, {}

        if request.method == "POST":
            questions, errors, cleaned, submission = _process_dynamic_form(request, "join")
            if submission:
                return HttpResponseRedirect(self.url + "?ok=1")

        ctx = self.get_context(request)
        ctx.update({"questions": questions, "form_errors": errors, "form_data": cleaned})
        return TemplateResponse(request, self.template, ctx)

    class Meta:
        verbose_name = "Ekibimize Katıl Sayfası"


# ---------------------------------------------------------------------------
# About Page  — /hakkimizda/
# ---------------------------------------------------------------------------

class AboutPage(Page):
    intro = models.TextField(verbose_name="Giriş Metni", default="CrewHub olarak, Türkiye'nin önde gelen etkinliklerinde markaların yanında yer alıyoruz.")
    body  = RichTextField(blank=True, verbose_name="Ana İçerik", help_text="Wagtail editöründen zengin içerik ekleyebilirsiniz.")
    stat_1_num   = models.CharField(max_length=20,  default="500+", verbose_name="İstatistik 1 – Sayı")
    stat_1_label = models.CharField(max_length=100, default="Tamamlanan Etkinlik", verbose_name="İstatistik 1 – Etiket")
    stat_2_num   = models.CharField(max_length=20,  default="48s",  verbose_name="İstatistik 2 – Sayı")
    stat_2_label = models.CharField(max_length=100, default="Ortalama Yanıt Süresi", verbose_name="İstatistik 2 – Etiket")
    stat_3_num   = models.CharField(max_length=20,  default="81",   verbose_name="İstatistik 3 – Sayı")
    stat_3_label = models.CharField(max_length=100, default="İl Geneli Hizmet", verbose_name="İstatistik 3 – Etiket")

    content_panels = Page.content_panels + [
        FieldPanel("intro"), FieldPanel("body"),
        MultiFieldPanel([
            FieldPanel("stat_1_num"), FieldPanel("stat_1_label"),
            FieldPanel("stat_2_num"), FieldPanel("stat_2_label"),
            FieldPanel("stat_3_num"), FieldPanel("stat_3_label"),
        ], heading="İstatistikler"),
    ]

    class Meta:
        verbose_name = "Hakkımızda Sayfası"


# ---------------------------------------------------------------------------
# Contact Page  — /iletisim/
# ---------------------------------------------------------------------------

class ContactPage(Page):
    intro         = models.TextField(verbose_name="Giriş Metni", default="Sorularınız için bize ulaşın. En kısa sürede dönüş yapıyoruz.")
    phone         = models.CharField(max_length=50,  default="+90 212 000 00 00", verbose_name="Telefon")
    phone_label   = models.CharField(max_length=100, default="Telefon",            verbose_name="Telefon Etiketi")
    email         = models.EmailField(               default="info@crewhub.com.tr", verbose_name="E-posta")
    email_label   = models.CharField(max_length=100, default="E-posta",            verbose_name="E-posta Etiketi")
    address       = models.TextField(                default="İstanbul, Türkiye",   verbose_name="Adres")
    address_label = models.CharField(max_length=100, default="Adres",              verbose_name="Adres Etiketi")
    working_hours = models.CharField(max_length=200, default="Pazartesi – Cuma, 09:00 – 18:00", verbose_name="Çalışma Saatleri")
    maps_embed_url = models.URLField(blank=True, verbose_name="Google Maps Gömme URL'si",
        help_text="Google Maps > Paylaş > Haritayı Yerleştir > src=... kısmındaki URL.")

    content_panels = Page.content_panels + [
        FieldPanel("intro"),
        MultiFieldPanel([
            FieldPanel("phone_label"), FieldPanel("phone"),
            FieldPanel("email_label"), FieldPanel("email"),
            FieldPanel("address_label"), FieldPanel("address"),
            FieldPanel("working_hours"),
        ], heading="İletişim Bilgileri"),
        FieldPanel("maps_embed_url"),
    ]

    class Meta:
        verbose_name = "İletişim Sayfası"
