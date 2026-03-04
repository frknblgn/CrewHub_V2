"""
Management command: python manage.py setup_site

Creates the default CrewHub homepage in Wagtail with all pre-filled content,
sets it as the site root, and removes the default Wagtail welcome page.

Run this ONCE after migrations and createsuperuser.
Re-running is safe — it detects existing content and exits early.
"""
from django.core.management.base import BaseCommand
from wagtail.models import Page, Site

from home.models import (
    FAQItem,
    HomePage,
    ProcessStep,
    ServiceCard,
    WhyCard,
)


class Command(BaseCommand):
    help = "Seed CrewHub with default homepage content."

    def handle(self, *args, **options):
        # ------------------------------------------------------------------ #
        # Guard: idempotent                                                   #
        # ------------------------------------------------------------------ #
        if HomePage.objects.exists():
            self.stdout.write(self.style.WARNING("HomePage already exists — skipping."))
            return

        root_page = Page.objects.filter(depth=1).first()
        if not root_page:
            self.stderr.write("Root page not found. Run migrations first.")
            return

        # ------------------------------------------------------------------ #
        # Create HomePage                                                     #
        # ------------------------------------------------------------------ #
        home_page = HomePage(
            title="CrewHub – Etkinlik Personel Ajansı",
            slug="crewhub",
            hero_title="Markanızı Temsil Edecek\nProfesyonel Ekip.",
            hero_subtitle=(
                "Fuar ve etkinlikleriniz için seçilmiş, eğitimli personel. "
                "48 saat içinde teklif alın."
            ),
            hero_primary_cta="Ücretsiz Teklif Alın",
            hero_secondary_cta="Ekibimize Katıl",
            trust_bar="500+ Etkinlik · 48 Saat Yanıt · Türkiye Geneli",
            why_title="Neden CrewHub?",
            services_title="Hizmetlerimiz",
            process_title="Nasıl Çalışır?",
            cta_title="Etkinliğiniz için Doğru Ekibi Planlayalım.",
            cta_subtitle="Taahhüt yok. Ücretsiz teklif.",
            cta_button_text="Teklif Alın",
            faq_title="Sık Sorulan Sorular",
            footer_phone="+90 212 000 00 00",
            footer_email="info@crewhub.com.tr",
            footer_address="İstanbul, Türkiye",
            footer_copyright="© 2025 CrewHub. Tüm hakları saklıdır.",
        )
        root_page.add_child(instance=home_page)
        self.stdout.write("  [OK] HomePage created")

        # ------------------------------------------------------------------ #
        # Why CrewHub cards                                                   #
        # ------------------------------------------------------------------ #
        why_data = [
            (
                "🎯",
                "Seçilmiş Kadro",
                "Her etkinlik için özenle seçilmiş, eğitimli ve deneyimli "
                "profesyoneller sağlıyoruz.",
            ),
            (
                "⚡",
                "48 Saat Teklif Garantisi",
                "Talebinizi aldıktan sonra 48 saat içinde size özel kadro "
                "teklifinizi sunuyoruz.",
            ),
            (
                "🛡️",
                "Son Dakika Desteği",
                "Acil personel ihtiyaçlarınızda bile yanınızdayız. "
                "7/24 destek ekibimiz hazır.",
            ),
        ]
        for i, (icon, title, desc) in enumerate(why_data):
            WhyCard.objects.create(
                page=home_page, sort_order=i, icon=icon, title=title, description=desc
            )
        self.stdout.write("  [OK] Why cards seeded")

        # ------------------------------------------------------------------ #
        # Service cards                                                       #
        # ------------------------------------------------------------------ #
        service_data = [
            (
                "🏛️",
                "Fuar & Stand Personeli",
                "Fuar ve sergi alanlarında markanızı en iyi şekilde temsil "
                "edecek uzman hostesler ve bilgi aktarım personeli.",
            ),
            (
                "🎤",
                "Kongre & MICE Ekibi",
                "Kongreler, toplantılar ve kurumsal etkinlikler için profesyonel "
                "karşılama, kayıt ve koordinasyon personeli.",
            ),
            (
                "📢",
                "Tanıtım & Promo Personeli",
                "Ürün lansmanları ve tanıtım kampanyaları için enerjik ve "
                "etkili promosyon ekipleri.",
            ),
            (
                "📅",
                "Dönemsel Personel Çözümleri",
                "Sezonluk ve proje bazlı personel ihtiyaçlarınız için "
                "hızlı, esnek ve uygun maliyetli çözümler.",
            ),
        ]
        for i, (icon, title, desc) in enumerate(service_data):
            ServiceCard.objects.create(
                page=home_page, sort_order=i, icon=icon, title=title, description=desc
            )
        self.stdout.write("  [OK] Service cards seeded")

        # ------------------------------------------------------------------ #
        # Process steps                                                       #
        # ------------------------------------------------------------------ #
        process_data = [
            (
                1,
                "Talebinizi İletin",
                "Teklif formunu doldurun. Etkinlik türünüzü, tarihini ve "
                "ihtiyacınız olan personel sayısını belirtin.",
            ),
            (
                2,
                "Kadro ve Teklif Sunalım",
                "48 saat içinde size özel kadro profilleri ve detaylı fiyat "
                "teklifini e-posta ile iletiyoruz.",
            ),
            (
                3,
                "Etkinlik Günü Ekip Hazır",
                "Onaylanan ekip, etkinlik gününde tam zamanında, hazır ve "
                "profesyonel olarak yerinde.",
            ),
        ]
        for i, (num, title, desc) in enumerate(process_data):
            ProcessStep.objects.create(
                page=home_page,
                sort_order=i,
                number=num,
                title=title,
                description=desc,
            )
        self.stdout.write("  [OK] Process steps seeded")

        # ------------------------------------------------------------------ #
        # FAQ items                                                           #
        # ------------------------------------------------------------------ #
        faq_data = [
            (
                "Personel temin süreci ne kadar sürer?",
                "Standart talepler için 48 saat içinde teklif sunuyoruz. "
                "Acil durumlar için aynı gün çözüm üretebiliyoruz.",
            ),
            (
                "Hangi şehirlerde hizmet veriyorsunuz?",
                "İstanbul, Ankara, İzmir başta olmak üzere Türkiye genelinde "
                "hizmet veriyoruz.",
            ),
            (
                "Personel eğitimleri sağlanıyor mu?",
                "Evet, tüm personelimiz etkinlik öncesinde markanıza özel "
                "brifing ve eğitimden geçirilir.",
            ),
            (
                "Minimum kaç kişilik talep alıyorsunuz?",
                "Tek kişilik talepten büyük ekiplere kadar her ölçekte "
                "hizmet sunuyoruz.",
            ),
        ]
        for i, (q, a) in enumerate(faq_data):
            FAQItem.objects.create(
                page=home_page, sort_order=i, question=q, answer=a
            )
        self.stdout.write("  [OK] FAQ items seeded")

        # ------------------------------------------------------------------ #
        # Remove Wagtail's default welcome page & update Site                #
        # ------------------------------------------------------------------ #
        old_pages = Page.objects.filter(depth=2).exclude(pk=home_page.pk)
        for p in old_pages:
            p.delete()
        self.stdout.write("  [OK] Default Wagtail page removed")

        site = Site.objects.first()
        if site:
            site.root_page = home_page
            site.hostname = "localhost"
            site.port = 8000
            site.site_name = "CrewHub"
            site.save()
        else:
            Site.objects.create(
                hostname="localhost",
                port=8000,
                root_page=home_page,
                is_default_site=True,
                site_name="CrewHub",
            )
        self.stdout.write("  [OK] Wagtail site configured")

        self.stdout.write(
            self.style.SUCCESS(
                "\nCrewHub is ready!\n"
                "  Homepage:   http://localhost:8000/\n"
                "  Quote form: http://localhost:8000/teklif/\n"
                "  Join team:  http://localhost:8000/ekibimize-katil/\n"
                "  CMS admin:  http://localhost:8000/admin/\n"
            )
        )
