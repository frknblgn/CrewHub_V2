# CrewHub — B2B Etkinlik Personel Ajansı Sitesi

Premium dark landing site for a trade fair / exhibition staffing agency.
Built with **Django 4.2 + Wagtail 5/6**, SQLite, vanilla CSS/JS.

---

## Quick Start (Windows)

### 1 — Prerequisites

- Python 3.10+ installed and on PATH
- Git (optional, for version control)
- VS Code (recommended)

### 2 — Clone / download the project

```cmd
cd C:\Users\PC
rem (project folder is already at C:\Users\PC\crewhub)
```

### 3 — Create and activate virtual environment

```cmd
cd crewhub
python -m venv venv
venv\Scripts\activate
```

You should see `(venv)` prefix in your terminal.

### 4 — Install dependencies

```cmd
pip install -r requirements.txt
```

### 5 — Configure environment

```cmd
copy .env.example .env
```

Open `.env` in VS Code and fill in:

| Variable       | Description                                              |
|---------------|----------------------------------------------------------|
| `SECRET_KEY`  | A long random string. Generate one at https://djecrety.ir |
| `DEBUG`       | `True` for local dev, `False` for production             |
| `ADMIN_EMAIL` | Email address to receive new quote requests              |
| `JOIN_TEAM_URL` | Full URL of your Google Form for join-team page        |

### 6 — Run migrations

```cmd
python manage.py makemigrations
python manage.py migrate
```

### 7 — Create a superuser (for Wagtail CMS admin)

```cmd
python manage.py createsuperuser
```

Follow the prompts to set username, email, password.

### 8 — Seed default content

```cmd
python manage.py setup_site
```

This creates the homepage with all default Turkish content and sets it as
the site root. **Run once only.** Re-running is safe — it detects existing
content and exits without changes.

### 9 — (Optional) Generate hero placeholder images

Real stock photos make a huge difference. Until then, run:

```cmd
python create_placeholder_images.py
```

This creates cinematic gradient JPGs at `static/images/hero-1.jpg` and
`static/images/hero-2.jpg`. The hero carousel will show real images when
they are present and fall back to CSS gradients if they are missing.

**Replacing with real photos:**
Drop 1920×1080 JPEG files at `static/images/hero-1.jpg` and `hero-2.jpg`.
Recommended sources: [Unsplash](https://unsplash.com), [Pexels](https://pexels.com)
Search: *trade fair staff*, *exhibition team*, *event hostess*.

### 10 — Start the development server

```cmd
python manage.py runserver
```

Visit:

| URL | Description |
|-----|-------------|
| http://localhost:8000/ | Homepage |
| http://localhost:8000/teklif/ | Get a Quote form |
| http://localhost:8000/teklif/basarili/ | Quote success page |
| http://localhost:8000/ekibimize-katil/ | Join the Team page |
| http://localhost:8000/admin/ | **Wagtail CMS admin** |
| http://localhost:8000/django-admin/ | Django admin (quote requests) |

---

## Editing Content in Wagtail

1. Go to http://localhost:8000/admin/ and log in with your superuser account.
2. In the left sidebar click **Pages**.
3. Click the **arrow** next to "Root" → click **CrewHub – Etkinlik Personel Ajansı**.
4. Click **Edit** in the top toolbar.
5. Edit any section (Hero, Why CrewHub, Services, Process, FAQ, Footer).
6. Click **Save draft** or **Publish** at the bottom.

> Changes appear instantly on the public site after publishing.

---

## Viewing Quote Requests

Quote requests submitted via `/teklif/` are:

1. **Saved to SQLite** — view at http://localhost:8000/django-admin/quote/quoterequest/
2. **Emailed to ADMIN_EMAIL** — in development, the email is **printed to the
   terminal** (console email backend). Switch to SMTP in production.

---

## Project Structure

```
crewhub/
├── .env.example             # Environment variable template
├── .gitignore
├── requirements.txt
├── manage.py
├── create_placeholder_images.py  # One-time helper for hero images
│
├── crewhub/                 # Django project package
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── home/                    # Wagtail HomePage app
│   ├── models.py            # HomePage + inline models (WhyCard, ServiceCard…)
│   └── management/commands/setup_site.py
│
├── quote/                   # Quote request form
│   ├── models.py            # QuoteRequest model
│   ├── forms.py             # Validated form with phone normalisation
│   ├── views.py
│   └── admin.py
│
├── join/                    # Join-the-team redirect page
│   └── views.py
│
├── templates/
│   ├── base.html            # Sticky header, footer, Google Fonts
│   ├── home/home_page.html  # Full homepage — all 6 sections
│   ├── quote/quote_form.html
│   ├── quote/quote_success.html
│   └── join/join_team.html
│
└── static/
    ├── css/main.css         # ~700 lines, all design tokens + responsive
    ├── js/hero-carousel.js  # Fade carousel, lazy image load, dot nav
    ├── js/main.js           # Mobile nav toggle, FAQ accordion
    └── images/              # Place hero-1.jpg and hero-2.jpg here
```

---

## Design Tokens (CSS custom properties)

| Token | Value | Usage |
|-------|-------|-------|
| `--bg` | `#0B0F14` | Page background |
| `--bg-2` | `#0E1520` | Alternate section background |
| `--blue-deep` | `#0D47A1` | Deep blue accents |
| `--blue-cta` | `#1565C0` | Primary button / CTA |
| `--blue-light` | `#1976D2` | Hover state, icons |
| `--slate` | `#546E7A` | Muted body text |
| `--slate-light` | `#90A4AE` | Secondary text |
| `--white` | `#FFFFFF` | Headings, CTAs |

Typography: **Plus Jakarta Sans** (headings, 700–800) · **Inter** (body, 400–600)

---

## Production Checklist

- [ ] Set `DEBUG=False` in `.env`
- [ ] Set a strong random `SECRET_KEY`
- [ ] Set `ALLOWED_HOSTS` to your real domain in `settings.py`
- [ ] Configure SMTP email (`EMAIL_BACKEND`, `EMAIL_HOST`, etc.)
- [ ] Run `python manage.py collectstatic`
- [ ] Serve static files via Nginx or WhiteNoise
- [ ] Replace placeholder hero images with real stock photos
- [ ] Set real `JOIN_TEAM_URL` in `.env`

---

## Commands Reference

```cmd
venv\Scripts\activate                  # Activate virtual environment
pip install -r requirements.txt        # Install / update packages
python manage.py makemigrations        # Create new migration files
python manage.py migrate               # Apply migrations to database
python manage.py createsuperuser       # Create CMS admin user
python manage.py setup_site            # Seed default homepage content
python manage.py runserver             # Start development server
python manage.py collectstatic         # Collect static files (production)
python create_placeholder_images.py    # Generate hero gradient JPGs
```
