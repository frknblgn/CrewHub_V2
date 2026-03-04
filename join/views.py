from django.conf import settings
from django.shortcuts import render


def join_team(request):
    """
    Ekibimize Katıl sayfası.
    URL önce Wagtail NavbarSettings snippet'inden, yoksa .env'den alınır.
    """
    try:
        from home.models import NavbarSettings
        nav = NavbarSettings.objects.first()
        join_url = nav.join_team_url if (nav and nav.join_team_url) else None
    except Exception:
        join_url = None

    if not join_url:
        join_url = getattr(settings, "JOIN_TEAM_URL", "#")

    return render(request, "join/join_team.html", {"join_url": join_url})
