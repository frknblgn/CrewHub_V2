"""
python manage.py setup_pages

Mevcut kuruluma ekleme yapar:
  - NavbarSettings snippet'ini oluşturur/günceller
  - Hakkımızda sayfasını oluşturur (/hakkimizda/)
  - İletişim sayfasını oluşturur (/iletisim/)

setup_site'dan farklı olarak mevcut veriyi silmez.
Güvenle tekrar çalıştırılabilir (idempotent).
"""
from django.conf import settings as django_settings
from django.core.management.base import BaseCommand

from home.models import AboutPage, ContactPage, HomePage, NavbarSettings


class Command(BaseCommand):
    help = "NavbarSettings, Hakkimizda ve Iletisim sayfalarini olusturur."

    def handle(self, *args, **options):
        # ------------------------------------------------------------------ #
        # 1. NavbarSettings snippet                                           #
        # ------------------------------------------------------------------ #
        nav, created = NavbarSettings.objects.get_or_create(pk=1)
        if created:
            nav.join_team_url = getattr(
                django_settings, "JOIN_TEAM_URL", "https://forms.gle/placeholder"
            )
            nav.cta_text = "Teklif Alın"
            nav.save()
            self.stdout.write("[OK] NavbarSettings olusturuldu")
        else:
            self.stdout.write("[--] NavbarSettings zaten var, atlanıyor")

        # ------------------------------------------------------------------ #
        # 2. Parent page (HomePage)                                           #
        # ------------------------------------------------------------------ #
        home_page = HomePage.objects.first()
        if not home_page:
            self.stderr.write(
                "HomePage bulunamadi. Once 'python manage.py setup_site' calistirin."
            )
            return

        # ------------------------------------------------------------------ #
        # 3. Hakkımızda                                                       #
        # ------------------------------------------------------------------ #
        if AboutPage.objects.exists():
            self.stdout.write("[--] AboutPage zaten var, atlanıyor")
        else:
            about = AboutPage(
                title="Hakkımızda",
                slug="hakkimizda",
                intro=(
                    "CrewHub olarak, Türkiye'nin önde gelen fuar ve etkinliklerinde "
                    "markaların güvenilir personel ortağıyız."
                ),
                body=(
                    "<h2>Hikayemiz</h2>"
                    "<p>2018 yılından bu yana etkinlik sektöründe faaliyet gösteren "
                    "CrewHub, her ölçekteki marka ve kuruluşa profesyonel personel "
                    "çözümleri sunmaktadır.</p>"
                    "<h2>Misyonumuz</h2>"
                    "<p>Her etkinlikte markanızı en iyi şekilde temsil edecek, "
                    "eğitimli ve seçilmiş kadroyu zamanında ve eksiksiz sağlamak.</p>"
                    "<h2>Neden Bizi Seçmelisiniz?</h2>"
                    "<p>Deneyimli kadromuz, geniş personel havuzumuz ve 48 saatlik "
                    "teklif garantimizle sektörün önünde yer alıyoruz.</p>"
                ),
                stat_1_num="500+",
                stat_1_label="Tamamlanan Etkinlik",
                stat_2_num="48s",
                stat_2_label="Ortalama Yanıt Süresi",
                stat_3_num="81",
                stat_3_label="İl Geneli Hizmet",
            )
            home_page.add_child(instance=about)
            self.stdout.write("[OK] AboutPage olusturuldu -> /hakkimizda/")

        # ------------------------------------------------------------------ #
        # 4. İletişim                                                         #
        # ------------------------------------------------------------------ #
        if ContactPage.objects.exists():
            self.stdout.write("[--] ContactPage zaten var, atlanıyor")
        else:
            contact = ContactPage(
                title="İletişim",
                slug="iletisim",
                intro=(
                    "Sorularınız, işbirliği teklifleriniz veya teklif talepleriniz "
                    "için bize ulaşın. En kısa sürede dönüş yapıyoruz."
                ),
                phone="+90 212 000 00 00",
                phone_label="Telefon",
                email="info@crewhub.com.tr",
                email_label="E-posta",
                address="Levent, İstanbul, Türkiye",
                address_label="Adres",
                working_hours="Pazartesi – Cuma, 09:00 – 18:00",
                maps_embed_url="",
            )
            home_page.add_child(instance=contact)
            self.stdout.write("[OK] ContactPage olusturuldu -> /iletisim/")

        self.stdout.write(
            self.style.SUCCESS(
                "\nTamamlandi!\n"
                "  Hakkimizda : http://localhost:8000/hakkimizda/\n"
                "  Iletisim   : http://localhost:8000/iletisim/\n"
                "  Navbar     : http://localhost:8000/admin/snippets/home/navbarsettings/\n"
            )
        )
