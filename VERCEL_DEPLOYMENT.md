# Vercel serverless deployment notes (Django)

## What this project is
- Django project: `BBMS` (settings: `BBMS.settings`, WSGI: `BBMS.wsgi:application`)
- Vercel entrypoint: `api/index.py` exposes `app` / `application`

## Required Vercel Project Settings
- Framework Preset: **Other**
- Root Directory: **repository root** (where `manage.py` and `vercel.json` live)
- Build/Install: handled by Vercel Python builder via `requirements.txt`
- Output Directory: **leave empty**

## Required Environment Variables (Vercel -> Project -> Settings -> Environment Variables)
Set at least these for Production (and Preview if you want previews to work):

- `DJANGO_SECRET_KEY` = a long random secret (required in production)
- `DJANGO_DEBUG` = `False`
- `DJANGO_ALLOWED_HOSTS` = your domains, comma-separated (e.g. `your-app.vercel.app`)
- `CSRF_TRUSTED_ORIGINS` = your full https origins, comma-separated (e.g. `https://your-app.vercel.app`)
- `DATABASE_URL` = a managed Postgres connection string (required for persistent data on Vercel)
- `DB_SSL_REQUIRE` = `true` (recommended for managed Postgres)

Optional:
- `TIME_ZONE` = `UTC` (default)
- `AXES_ENABLED` = `true`
- `AXES_FAILURE_LIMIT` = `5`
- `AXES_COOLOFF_TIME` = `1`
- `RUN_MIGRATIONS_ON_STARTUP` = `true` (only if you understand cold-start cost; prefer running migrations manually)
- `RUN_COLLECTSTATIC_ON_STARTUP` = `false` (static is collected during build; see note below)

## Important: Database on Vercel
Vercel serverless functions have an **ephemeral, read-only** filesystem. SQLite WILL NOT persist and may fail to write.
Use a managed Postgres (Vercel Postgres / Neon / Supabase / Render Postgres) and set `DATABASE_URL`.

Run migrations against the production database from a trusted environment (local machine/CI) with the same `DATABASE_URL`:
`python manage.py migrate`

## Static files
WhiteNoise is configured. For Vercel, static files should be collected at build time.
If you need Vercel to serve `/static/*` from the deployment, ensure `collectstatic` runs in build
and that files land in `staticfiles/`. The safest approach is to run:
`python manage.py collectstatic --noinput`
as part of deployment (or via CI) against the same code.

## Demo admin
The app auto-creates a demo admin `admin`/`admin123` on startup (see `accounts/apps.py`) when DB is ready.
Change/remove this for real production use.
