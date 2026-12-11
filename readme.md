# FixMate: Phase 1 (current files, meanings and flow)

## Run

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py seed_data
python manage.py createsuperuser
python manage.py runserver
python manage.py test
```

---

## The big picture

Three apps, each with one job:

- **catalog** holds what can be booked (categories, services, areas).
- **accounts** holds who the people are (users, provider profiles, login).
- **marketplace** holds the deal cycle (requests, offers, bookings, reviews).

The dependency runs one way only: `catalog -> accounts -> marketplace`. A later app can use an earlier one, never the reverse.

---

## Project config (`fixmate/`)

| File | Meaning |
|---|---|
| `settings.py` | Registers the three apps, sets `AUTH_USER_MODEL = "accounts.User"`, tells Django where `templates/`, `static/` and `media/` are, and reads secrets from `.env`. |
| `urls.py` | The front door. Sends `/admin/` to Django admin and every other path to each app's own `urls.py`. Serves uploaded images in development. |
| `manage.py` | Command runner (`runserver`, `migrate`, `test`, `seed_data`). |
| `.env.example` | Template for secrets (`SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`). |

## catalog

| File | Meaning |
|---|---|
| `models.py` | `ServiceCategory`, `Service` (belongs to a category), `ServiceArea`. |
| `views.py` | `HomeView`, `AboutView`, `CategoryListView`. They only fetch categories and pick a template. |
| `urls.py` | Maps `/`, `/about/`, `/categories/` to those views. |
| `admin.py` | Lets staff manage categories, services and areas, so nothing is hardcoded. |
| `management/commands/seed_data.py` | Fills the database with starter categories, services and 8 Lahore areas. Safe to run twice. |
| `templates/catalog/` | `home.html`, `about.html`, `categories.html`. |

## accounts

| File | Meaning |
|---|---|
| `models.py` | `User` (extends Django's user with role, phone, picture) and `ProviderProfile` (bio, experience, verification status, services, areas). |
| `forms.py` | `RegisterForm`, `LoginForm`, `ProfileForm`. They validate input; an empty phone becomes NULL, and pictures go through the image check. |
| `validators.py` | `check_image()`: allows JPG, PNG or WEBP only, enforces the size limit, and renames the file to a random UUID. |
| `views.py` | `RegisterView`, `UserLoginView`, `ProfileView`, plus `dashboard_url_for()` which decides where each kind of user lands. |
| `mixins.py` | The guards. `CustomerRequiredMixin` and `ProviderRequiredMixin` allow only that role; `ApprovedProviderRequiredMixin` is for Phase 2. Staff never pass these checks. |
| `urls.py` | `/register/`, `/login/`, `/logout/`, `/profile/`. |
| `signals.py` | When a user is deleted, removes their picture file from disk. |
| `apps.py` | Loads the signals when Django starts. |
| `admin.py` | User and ProviderProfile management. |
| `tests.py` | Phase 1 smoke tests. |
| `templates/accounts/` | `register.html`, `login.html`, `profile.html`. |

## marketplace

| File | Meaning |
|---|---|
| `models.py` | `ServiceRequest`, `RequestImage`, `Offer`, `Booking`, `Review`, `ReviewImage`, with their status codes and database constraints (price above 0, rating 1 to 5, one offer per provider per request). |
| `views/dashboard_views.py` | `CustomerDashboardView` and `ProviderDashboardView`, each protected by its role mixin. |
| `urls.py` | `/customer/dashboard/` and `/provider/dashboard/`. |
| `signals.py` / `apps.py` | Delete request and review image files when their records are deleted. |
| `admin.py` | Registers all six models. |
| `forms/`, `services/`, `tests/` | Empty packages for now. Phases 2 to 4 fill them. |
| `templates/marketplace/` | Placeholder dashboards. |

## Shared (`templates/` and `static/`)

| File | Meaning |
|---|---|
| `base.html` | The page layout every template extends. Loads the CSS and the three JS files. |
| `_navbar.html` | Menu that changes by role. Logout is a POST form. |
| `_footer.html`, `_messages.html` | Footer and the success/error banners. |
| `_pagination.html`, `_status_badge.html` | Reusable pieces, used from Phase 2. |
| `main.css` | All styling, built on CSS variables. |
| `image_preview.js` | Shows thumbnails for file inputs marked `data-preview`. |
| `confirm.js` | Asks "are you sure?" on forms marked `data-confirm`. |
| `form_helpers.js` | Disables the submit button after click and warns when min budget exceeds max. |

---

## How a request flows

```
Browser
 -> fixmate/urls.py      picks the app
 -> app urls.py          finds the view by path
 -> view (mixin first)   checks login and role
 -> form                 validates input
 -> model / database     reads or writes
 -> template             renders HTML inside base.html
 -> Browser
```

Each layer has one job: views handle the request, forms validate, models store, templates display.

## Example: registering a customer

1. `/register/` goes through `fixmate/urls.py` to `accounts/urls.py`, which runs `RegisterView`.
2. `RegisterView` shows `register.html` with `RegisterForm`.
3. On submit, the form checks username, email and password rules. It turns an empty phone into NULL and runs the picture through `check_image()`.
4. `form.save()` hashes the password and creates the `User` row.
5. The view logs the user in and calls `dashboard_url_for()`, which returns the customer dashboard URL.
6. `/customer/dashboard/` runs `CustomerDashboardView`. `CustomerRequiredMixin` checks the role first, and then `customer_dashboard.html` renders.

## Example: role protection

| Who opens what | Result |
|---|---|
| Anonymous opens a dashboard | Redirected to login |
| Customer opens the provider dashboard | 403 |
| Provider opens the customer dashboard | 403 |
| Staff opens either dashboard | 403, because staff use `/admin/` |

## Example: login redirect

`UserLoginView` authenticates, then `dashboard_url_for()` sends staff to the admin, providers to the provider dashboard and customers to the customer dashboard. It uses URL names only, so `accounts` never imports `marketplace`.
