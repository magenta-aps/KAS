from project.settings.base import TESTING

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "django_rq",
    "prisme",
    "kas",
    "eskat",
    "worker",
    "rest_framework",
    "rest_framework.authtoken",
    "django_filters",
    "simple_history",
    "watchman",
    "django_extensions",
    "metrics",
]

if not TESTING:
    INSTALLED_APPS = [
        *INSTALLED_APPS,
        "debug_toolbar",
    ]
