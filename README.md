# Blood Bank Management System

> A Django-based blood bank management system for managing donors, blood requests, admin workflows, authentication, dashboards, and PDF reports.

Blood Bank Management System is a full-stack web application built with **Django, PostgreSQL, Bootstrap, Docker, Gunicorn, Whitenoise, and WeasyPrint**.

The project helps manage blood donation and request workflows through separate user and admin experiences. It includes custom authentication, donor/request forms, admin verification actions, real-time dashboard summaries, security protections, and PDF report generation.

---


---

## Demo Admin Access

Use the following demo account to preview the admin dashboard:

```txt
Username: admin
Password: admin123
````

> This demo account is for preview purposes only. Do not submit real personal or medical data.

---

## Table of Contents

* [Motivation](#motivation)
* [Project Overview](#project-overview)
* [Core Features](#core-features)
* [Architecture](#architecture)
* [System Workflow](#system-workflow)
* [Tech Stack](#tech-stack)
* [Key Files and Responsibilities](#key-files-and-responsibilities)
* [Screenshots](#screenshots)
* [Local Development Setup](#local-development-setup)
* [Environment Variables](#environment-variables)
* [PDF Report](#pdf-report)
* [Testing](#testing)
* [Deployment Notes](#deployment-notes)
* [Limitations](#limitations)
* [Future Improvements](#future-improvements)
* [Publication](#publication)
* [Why This Project Matters](#why-this-project-matters)
* [Author](#author)
* [License](#license)

---

## Motivation

Blood donation systems require clear coordination between donors, requesters, and administrators.

A basic form-based system is not enough when records need to be verified, reviewed, managed, and summarized. This project was built to demonstrate a complete Django application that handles real-world workflows such as:

* donor registration,
* blood request submission,
* admin review,
* verification status updates,
* dashboard reporting,
* PDF summary generation,
* and secure staff access.

The project focuses on backend fundamentals, database-driven workflows, authentication, admin operations, security, deployment, and clean user-facing pages.

---

## Project Overview

Blood Bank Management System provides two main workflows:

1. User workflow for donors and requesters.
2. Admin workflow for staff members managing blood donation and request records.

Users can sign up, log in, submit donation forms, submit request forms, and view their own dashboard.

Admins can log in through a staff-only route, view dashboard summaries, review donors and requests, toggle verification statuses, delete records, inspect recent activity, and generate PDF reports.

The app is deployed on Render and uses PostgreSQL in production.

---

## Core Features

### 1. User Authentication

The application includes a custom user authentication flow.

Users can:

* sign up,
* log in,
* manage their profile,
* submit donation forms,
* submit blood request forms,
* and view their donation/request history.

CAPTCHA protection is included to reduce automated abuse.

---

### 2. Donor Management

Users can submit donor information including:

* name,
* blood group,
* contact details,
* location,
* and availability-related information.

Admins can review donor records and update verification status.

---

### 3. Blood Request Management

Users can submit blood request details including:

* patient information,
* required blood group,
* units needed,
* contact details,
* and request reason.

Admins can review, verify, or remove requests.

---

### 4. Admin Dashboard

The admin dashboard provides a central control panel for managing the system.

It includes:

* donor summaries,
* request summaries,
* recent activity tables,
* verification actions,
* delete actions,
* status indicators,
* and PDF report access.

---

### 5. Security Protections

The app includes several security-focused features:

* CSRF protection,
* CAPTCHA validation,
* staff-only admin access,
* Django Axes brute-force protection,
* secure password handling,
* and confirmation prompts for destructive actions.

---

### 6. PDF Reporting

Admins can generate downloadable PDF reports containing blood donation and request summaries.

The report is generated using WeasyPrint and real-time database data.

---

### 7. Responsive UI

The frontend uses Bootstrap and custom styling to support:

* clean forms,
* dashboard cards,
* responsive tables,
* mobile-friendly layouts,
* and readable admin pages.

---

## Architecture

```txt
User / Admin
    |
    v
Django Views
    |
    v
Forms / Authentication / Permissions
    |
    v
Django ORM
    |
    v
PostgreSQL / SQLite
    |
    v
Templates + Bootstrap UI
```

### Deployment Architecture

```txt
Render Web Service
    |
    v
Docker Container
    |
    v
Gunicorn + Django
    |
    v
PostgreSQL Database
    |
    v
Whitenoise Static File Serving
```

---

## System Workflow

1. Users register or log in through the custom authentication system.
2. Users submit donor or blood request forms.
3. Django validates form data and stores records in the database.
4. Admin users log in through the staff dashboard.
5. Admins review donor and request records.
6. Admins toggle verification statuses or delete records when needed.
7. Dashboard cards display current summary counts.
8. Admins can generate PDF reports from live system data.
9. The deployed app runs on Render with production environment variables.

---

## Tech Stack

### Backend

* Django 5.2
* Python 3.11
* Django ORM
* Django Forms
* Django Templates

### Database

* PostgreSQL for production
* SQLite for local development

### Frontend

* Bootstrap 5
* HTML
* CSS
* Django widget tweaks

### Security

* Django authentication
* Django Axes
* CSRF protection
* CAPTCHA
* Staff-only route protection

### Reporting

* WeasyPrint
* PDF generation from templates

### Deployment

* Docker
* Render
* Gunicorn
* Whitenoise

---

## Key Files and Responsibilities

Common project responsibilities include:

* `manage.py`
  Django command-line entry point.

* `settings.py`
  Django configuration, installed apps, middleware, database settings, static files, and environment-based settings.

* `urls.py`
  Main URL routing for application pages and admin routes.

* `models.py`
  Database models for donors, blood requests, user-related records, and system entities.

* `forms.py`
  Django forms for signup, login, donor submission, blood requests, and admin actions.

* `views.py`
  Core view logic for user pages, admin dashboard, donor/request workflows, and PDF report generation.

* `templates/`
  HTML templates for authentication pages, dashboards, forms, tables, and reports.

* `static/`
  CSS, JavaScript, images, and screenshot assets.

* `Dockerfile`
  Container setup for deployment.

* `render.yaml`
  Render deployment configuration, if present.

---

## Screenshots

Below are screenshots from the running application.

### Signup Page

Custom user signup page with CAPTCHA protection.

![Signup Page](screenshots/Signup.png)

---

### Login Page

Login page for users and staff.

![Login Page](screenshots/login.png)

---

### Admin Dashboard

Admin dashboard with summary cards and management actions.

![Admin Dashboard](screenshots/admin_dash.png)

---

### User Dashboard

User dashboard showing donation and request activity.

![User Dashboard](screenshots/User_dash.png)

---

### Donation Form

Blood donation form submission page.

![Donation Form](screenshots/donate.png)

---

### Blood Request Form

Blood request form submission page.

![Blood Request Form](screenshots/request.png)

---

### PDF Report

Generated PDF summary report.

![PDF Report](screenshots/pdf_report.png)

---

## Local Development Setup

### Prerequisites

Make sure you have installed:

* Python
* pip
* Git
* PostgreSQL, optional
* Docker, optional

---


### 2. Create and Activate Virtual Environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
source .venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Create Environment File

Create a `.env` file in the project root.

```env
DJANGO_SECRET_KEY=your-local-secret-key
DJANGO_DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
CSRF_TRUSTED_ORIGINS=http://127.0.0.1:8000
```

---

### 5. Run Migrations

```bash
python manage.py migrate
```

---

### 6. Create Admin User

```bash
python manage.py createsuperuser
```

---

### 7. Start Development Server

```bash
python manage.py runserver
```

The app will be available at:

```txt
http://127.0.0.1:8000
```

---

## Environment Variables

Example local environment:

```env
DJANGO_SECRET_KEY=your-local-secret-key
DJANGO_DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
CSRF_TRUSTED_ORIGINS=http://127.0.0.1:8000
DATABASE_URL=sqlite:///db.sqlite3
```

Example production environment:

```env
DJANGO_SECRET_KEY=your-production-secret-key
DJANGO_DEBUG=False
ALLOWED_HOSTS=bloodbank-backend-zvbu.onrender.com
CSRF_TRUSTED_ORIGINS=https://bloodbank-backend-zvbu.onrender.com
DATABASE_URL=your-production-postgresql-url
```

Do not commit real `.env` files.

---

## PDF Report

Admin users can download a blood summary report from:

```txt
/blood/report/pdf/
```

The report is generated using WeasyPrint and includes real-time data from the database.

---

## Testing

If tests are available in the project, run:

```bash
python manage.py test
```

Recommended test coverage includes:

* user signup,
* user login,
* donor form submission,
* request form submission,
* admin login protection,
* verification status updates,
* PDF report generation,
* and dashboard rendering.

---

## Deployment Notes

This project is deployed on Render using Docker.

The deployment uses:

* Docker containerization,
* Gunicorn as the production server,
* Whitenoise for static files,
* PostgreSQL as the production database,
* environment variables for secrets,
* and Render-managed deployment logs.

Live app:

```txt
https://bloodbank-backend-zvbu.onrender.com
```

Health check endpoint:

```txt
/healthz
```

---

## Limitations

* The project is designed for portfolio, academic, and demo use.
* It is not intended for real medical or emergency production use.
* Demo credentials should not be used for real data.
* Advanced role-based permissions can be improved.
* Notification workflows are not implemented.
* Search and filtering can be expanded.
* Test coverage can be improved.
* Deployment currently depends on Render-hosted infrastructure.

---

## Future Improvements

Planned improvements include:

* stronger role-based access control,
* email notifications for donation/request status updates,
* improved search and filtering,
* pagination for large donor/request tables,
* audit logs for admin actions,
* better analytics charts,
* automated test suite expansion,
* CI/CD workflow,
* improved seed/demo data,
* API endpoints for frontend integration,
* and deployment monitoring.

---



## Why This Project Matters

Blood Bank Management System demonstrates practical Django development beyond basic CRUD.

It shows the ability to:

* design user and admin workflows,
* build secure authentication flows,
* model database-backed forms,
* implement staff-only dashboard behavior,
* manage donor and request records,
* protect routes and forms with security middleware,
* generate PDF reports,
* configure production deployment,
* and deploy a working Django application to Render.

This project is useful for demonstrating backend fundamentals, Django workflow knowledge, deployment experience, and the ability to build complete web applications.

---
