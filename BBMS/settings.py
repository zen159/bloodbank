from pathlib import Path
import os
import dj_database_url
from dotenv import load_dotenv

# Load environment variables from a .env file when present (local/dev convenience).
# Real deployments (Vercel/Render) should provide environment variables via the platform.
load_dotenv()

# Project base directory
BASE_DIR = Path(__file__).resolve().parent.parent


def _split_env_list(value, default=""):
    """Split a comma-separated env var into a clean list."""
    raw = value if value is not None else default
    return [item.strip() for item in raw.split(",") if item.strip()]


# -------------------------------
# Security / environment settings
# -------------------------------
# Accept DJANGO_SECRET_KEY (preferred) and fall back to SECRET_KEY for compatibility.
SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY") or os.environ.get("SECRET_KEY")

DEBUG = os.environ.get("DJANGO_DEBUG", os.environ.get("DEBUG", "False")).strip().lower() in (
    "1",
    "true",
    "yes",
    "on",
)

# Vercel sets VERCEL_ENV / VERCEL_URL in deployed environments.
VERCEL_ENV = os.environ.get("VERCEL_ENV")  # 'production' | 'preview' | 'development' | None
VERCEL_URL = os.environ.get("VERCEL_URL")  # e.g. my-app.vercel.app
IS_VERCEL = bool(os.environ.get("VERCEL") or VERCEL_ENV)

if not SECRET_KEY:
    # Allow an explicit, clearly-insecure fallback only for local debug.
    # Any deployed/production-like environment must provide a real secret.
    if DEBUG and not IS_VERCEL:
        SECRET_KEY = "django-insecure-local-dev-only-change-me"
    else:
        raise ValueError(
            "DJANGO_SECRET_KEY is not set. Configure DJANGO_SECRET_KEY in your environment "
            "(Vercel Project Settings -> Environment Variables) before deploying."
        )

ALLOWED_HOSTS = _split_env_list(
    os.environ.get("DJANGO_ALLOWED_HOSTS") or os.environ.get("ALLOWED_HOSTS"),
    default="localhost,127.0.0.1",
)

# Always allow Vercel deployment domains (production + preview) so deploys don't 400.
_vercel_defaults = [".vercel.app", ".now.sh"]
for _host in _vercel_defaults:
    if _host not in ALLOWED_HOSTS:
        ALLOWED_HOSTS.append(_host)

# Include the specific Vercel deployment URL when provided.
if VERCEL_URL and VERCEL_URL not in ALLOWED_HOSTS:
    ALLOWED_HOSTS.append(VERCEL_URL)

# Allow Render hostname compatibility if present (existing deployment target).
RENDER_EXTERNAL_HOSTNAME = os.environ.get("RENDER_EXTERNAL_HOSTNAME")
if RENDER_EXTERNAL_HOSTNAME and RENDER_EXTERNAL_HOSTNAME not in ALLOWED_HOSTS:
    ALLOWED_HOSTS.append(RENDER_EXTERNAL_HOSTNAME)

# CSRF trusted origins must include scheme. Accept comma-separated env var.
CSRF_TRUSTED_ORIGINS = _split_env_list(
    os.environ.get("CSRF_TRUSTED_ORIGINS"),
    default="http://localhost:8000,http://127.0.0.1:8000,https://*.vercel.app,https://*.now.sh",
)
# Add the current Vercel URL as a trusted origin if available.
if VERCEL_URL:
    _vercel_origin = f"https://{VERCEL_URL}"
    if _vercel_origin not in CSRF_TRUSTED_ORIGINS:
        CSRF_TRUSTED_ORIGINS.append(_vercel_origin)
if RENDER_EXTERNAL_HOSTNAME:
    _render_origin = f"https://{RENDER_EXTERNAL_HOSTNAME}"
    if _render_origin not in CSRF_TRUSTED_ORIGINS:
        CSRF_TRUSTED_ORIGINS.append(_render_origin)

SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
USE_X_FORWARDED_HOST = True

# -------------------------------
# Installed Apps
# -------------------------------
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "blood",
    "axes",
    "accounts",
    "captcha",
    "widget_tweaks",
]

# -------------------------------
# Middleware
# -------------------------------
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "axes.middleware.AxesMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

# -------------------------------
# Authentication Backends
# -------------------------------
AUTHENTICATION_BACKENDS = [
    "axes.backends.AxesBackend",
    "django.contrib.auth.backends.ModelBackend",
]

# -------------------------------
# URL & Templates
# -------------------------------
ROOT_URLCONF = "BBMS.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "BBMS.wsgi.application"

# -------------------------------
# Database
# -------------------------------
# Production (Vercel): provide DATABASE_URL pointing to a managed Postgres database.
# Local development: falls back to SQLite.
# NOTE: Vercel serverless filesystem is ephemeral/read-only; do NOT rely on SQLite
# for persistent production data on Vercel.
DATABASE_URL = os.environ.get("DATABASE_URL", "").strip()
if DATABASE_URL:
    # Enable SSL for non-sqlite managed databases when not explicitly disabled.
    _db_ssl_require = os.environ.get("DB_SSL_REQUIRE")
    if _db_ssl_require is None:
        # Default: require SSL in production-ish environments, not for local/debug.
        _db_ssl_require = "false" if DEBUG else "true"
    ssl_require = str(_db_ssl_require).strip().lower() in ("1", "true", "yes", "on")

    DATABASES = {
        "default": dj_database_url.parse(
            DATABASE_URL,
            conn_max_age=600,
            ssl_require=ssl_require,
        )
    }
else:
    # Local/dev fallback (and Vercel build-time when no DB configured).
    # On Vercel this is ephemeral and NOT suitable for real data.
    _sqlite_name = os.environ.get("SQLITE_NAME", "").strip()
    if IS_VERCEL and not _sqlite_name:
        # Use /tmp on Vercel to avoid read-only /var/task errors during build/import.
        _sqlite_name = "/tmp/db.sqlite3"
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": _sqlite_name or (BASE_DIR / "db.sqlite3"),
        }
    }

# -------------------------------
# Password Validators
# -------------------------------
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# -------------------------------
# Internationalization
# -------------------------------
LANGUAGE_CODE = "en-us"
TIME_ZONE = os.environ.get("TIME_ZONE", "UTC")
USE_I18N = True
USE_TZ = True

# -------------------------------
# Static Files
# -------------------------------
STATIC_URL = "/static/"
# On Vercel, the source dir is read-only at runtime but /tmp is writable.
# Collectstatic can target /tmp/staticfiles when RUN_COLLECTSTATIC_ON_STARTUP is used.
_default_static_root = "/tmp/staticfiles" if IS_VERCEL else str(BASE_DIR / "staticfiles")
STATIC_ROOT = os.environ.get("STATIC_ROOT", _default_static_root)
# Include a project-level static dir if it exists (keeps existing behavior flexible).
_static_dir = BASE_DIR / "static"
STATICFILES_DIRS = [_static_dir] if _static_dir.exists() else []

# WhiteNoise: serve compressed static files. Use non-manifest storage by default to
# avoid collectstatic failures on missing manifest entries in serverless builds;
# opt into manifest storage with WHITENOISE_MANIFEST=1 when desired.
_use_manifest = os.environ.get("WHITENOISE_MANIFEST", "").strip().lower() in ("1", "true", "yes", "on")
STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": (
            "whitenoise.storage.CompressedManifestStaticFilesStorage"
            if _use_manifest
            else "whitenoise.storage.CompressedStaticFilesStorage"
        ),
    },
}

# -------------------------------
# Media files
# -------------------------------
# NOTE: Vercel serverless filesystem is ephemeral. For persistent uploads use
# external storage (S3/Cloudinary/etc.). For now we define MEDIA_* so existing
# code works locally.
MEDIA_URL = "/media/"
_default_media_root = "/tmp/media" if IS_VERCEL else str(BASE_DIR / "media")
MEDIA_ROOT = os.environ.get("MEDIA_ROOT", _default_media_root)

# -------------------------------
# Default Primary Key
# -------------------------------
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# -------------------------------
# Session & Login Behavior
# -------------------------------
LOGIN_URL = "login"
SESSION_EXPIRE_AT_BROWSER_CLOSE = True
LOGIN_REDIRECT_URL = "/accounts/dashboard/"

# -------------------------------
# Django Axes Configuration
# -------------------------------
AXES_FAILURE_LIMIT = int(os.environ.get("AXES_FAILURE_LIMIT", "5"))
AXES_COOLOFF_TIME = int(os.environ.get("AXES_COOLOFF_TIME", "1"))  # hours
AXES_LOCKOUT_CALLABLE = "blood.views.custom_lockout_response"
AXES_ENABLED = os.environ.get("AXES_ENABLED", "true").strip().lower() in ("1", "true", "yes", "on")

# -------------------------------
# Security headers / cookies
# -------------------------------
# Secure cookies in production (HTTPS). Keep local HTTP dev working.
_is_secure_env = (not DEBUG) or IS_VERCEL or bool(RENDER_EXTERNAL_HOSTNAME)
CSRF_COOKIE_SECURE = _is_secure_env
SESSION_COOKIE_SECURE = _is_secure_env
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_REFERRER_POLICY = "same-origin"
X_FRAME_OPTIONS = "DENY"
# Redirect HTTP->HTTPS in production by default (Vercel/Render terminate TLS at proxy).
# Set SECURE_SSL_REDIRECT=false explicitly if you need to disable (not recommended).
SECURE_SSL_REDIRECT = os.environ.get(
    "SECURE_SSL_REDIRECT",
    "false" if (DEBUG or not _is_secure_env) else "true",
).strip().lower() in ("1", "true", "yes", "on")
# HSTS: enabled by default in production (safe defaults for Vercel/Render HTTPS).
# Override via env if needed.
SECURE_HSTS_SECONDS = int(os.environ.get("SECURE_HSTS_SECONDS", "0" if DEBUG else "31536000"))
SECURE_HSTS_INCLUDE_SUBDOMAINS = os.environ.get(
    "SECURE_HSTS_INCLUDE_SUBDOMAINS", "false" if DEBUG else "true"
).strip().lower() in ("1", "true", "yes", "on")
SECURE_HSTS_PRELOAD = os.environ.get(
    "SECURE_HSTS_PRELOAD", "false" if DEBUG else "true"
).strip().lower() in ("1", "true", "yes", "on")

# -------------------------------
# Logging (visible in Vercel function logs)
# -------------------------------
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {
        "console": {"class": "logging.StreamHandler"},
    },
    "root": {"handlers": ["console"], "level": os.environ.get("LOG_LEVEL", "INFO")},
}

