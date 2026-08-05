# DevSearch

A developer directory and portfolio platform built with Django. Developers create a profile, list their skills, and showcase projects; the community can browse, search, vote, and leave feedback.

## Features

- **Developer profiles** — bio, location, skills, social links, profile picture
- **Project showcase** — title, description, tags, demo/source links, featured image
- **Voting & reviews** — up/down vote projects with a comment; vote ratio computed automatically
- **Search & pagination** — search developers by name/skill and projects by title/tag
- **Messaging** — send a message to another developer, with an inbox for received messages
- **Authentication** — registration, login/logout, and ownership-based permissions (only you can edit or delete your own projects and skills)

## Tech Stack

- Python / Django 5.1
- SQLite (default, dev database)
- Bootstrap-based custom templates
- WhiteNoise for static file serving

## Getting Started

### 1. Clone and set up a virtual environment

```bash
git clone https://github.com/<your-username>/devsearch.git
cd devsearch
python -m venv env
```

Activate it:

```bash
# Windows
env\Scripts\activate

# macOS/Linux
source env/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Apply migrations

```bash
python manage.py migrate
```

### 4. (Optional) Seed demo data

Populates the database with a couple of realistic demo developers and projects:

```bash
python manage.py seed
```

Seeded accounts share the password `devsearch2026`.

### 5. Run the development server

```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000/`.

## Project Structure

```
devsearch/       # Django project settings, root URLs
projects/        # Project, Tag, and Review models + views/templates
users/           # Profile, Skill, and Message models + views/templates
templates/        # Shared base templates (navbar, footer, main layout)
static/          # CSS, JS, and image assets
media/           # User-uploaded images (profile pictures, project screenshots)
```

## Notes

- `SECRET_KEY` and `DEBUG` in `devsearch/settings.py` are set for local development. Move these to environment variables before deploying publicly.
- The SQLite database file is not tracked in version control; run migrations (and optionally the seed command) after cloning.
