"""
Vercel serverless entrypoint for the Django BBMS project.

Vercel's Python runtime imports this module and looks for a WSGI-compatible
`app` (or `application`/`handler`). We expose the Django WSGI app here and
run collectstatic/migrations on cold start when running on Vercel (opt-in via
env vars, with safe defaults for static collection).
"""

import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "BBMS.settings")

# Initialize Django WSGI app.
from django.core.wsgi import get_wsgi_application  # noqa: E402

application = get_wsgi_application()
app = application


def _startup():
    """
    Vercel serverless cold-start tasks.

    - collectstatic: runs automatically on Vercel when STATIC_ROOT is writable
      and looks empty, unless RUN_COLLECTSTATIC_ON_STARTUP is explicitly set to
      "false". This makes WhiteNoise able to serve static assets.
    - migrate: only when RUN_MIGRATIONS_ON_STARTUP=true (recommended to run
      manually against the production DB instead).
    """
    is_vercel = bool(os.environ.get("VERCEL") or os.environ.get("VERCEL_ENV"))
    if not is_vercel:
        return

    run_migrations = os.environ.get("RUN_MIGRATIONS_ON_STARTUP", "").strip().lower() in (
        "1", "true", "yes", "on"
    )
    collectstatic_env = os.environ.get("RUN_COLLECTSTATIC_ON_STARTUP", "").strip().lower()
    if collectstatic_env in ("0", "false", "no", "off"):
        run_collectstatic = False
    elif collectstatic_env in ("1", "true", "yes", "on"):
        run_collectstatic = True
    else:
        # Auto: run collectstatic on Vercel when target dir is in /tmp or missing.
        static_root = os.environ.get("STATIC_ROOT", "/tmp/staticfiles")
        run_collectstatic = static_root.startswith("/tmp") or not os.path.exists(static_root)

    if not (run_migrations or run_collectstatic):
        return

    try:
        import django
        from django.conf import settings
        from django.core.management import call_command

        django.setup()

        if run_collectstatic:
            static_root = str(settings.STATIC_ROOT)
            # Only collect if directory is missing or empty.
            needs_collect = (not os.path.exists(static_root)) or (
                os.path.isdir(static_root) and not os.listdir(static_root)
            )
            if needs_collect:
                os.makedirs(static_root, exist_ok=True)
                call_command("collectstatic", "--noinput", "--clear")
                print(f"[vercel startup] collectstatic completed -> {static_root}")
            else:
                print(f"[vercel startup] collectstatic skipped (already present): {static_root}")

        if run_migrations:
            call_command("migrate", "--noinput")
            print("[vercel startup] migrations completed")
    except Exception as exc:
        # Don't crash import on startup-task failure; log and continue.
        # The real error (e.g. missing DB) will surface on the actual request.
        print(f"[vercel startup] startup task warning: {exc}")


_startup()
