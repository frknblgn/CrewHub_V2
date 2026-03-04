from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from wagtail.admin import urls as wagtailadmin_urls
from wagtail import urls as wagtail_urls
from wagtail.documents import urls as wagtaildocs_urls

urlpatterns = [
    # Django built-in admin (for QuoteRequest management)
    path("django-admin/", admin.site.urls),
    # Wagtail CMS admin
    path("admin/", include(wagtailadmin_urls)),
    # Wagtail documents
    path("documents/", include(wagtaildocs_urls)),
    # App routes — must come BEFORE wagtail catch-all
    # Wagtail page routing — catch-all, must be LAST
    path("", include(wagtail_urls)),
]

# Serve media files in development
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
