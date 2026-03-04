from .models import NavigationSettings


def global_navbar(request):
    """
    Injects navbar_settings into every template.
    Managed via Wagtail Admin → Settings → Navigasyon Ayarları.
    """
    try:
        nav = NavigationSettings.for_request(request)
    except Exception:
        nav = None
    return {"navbar_settings": nav}
