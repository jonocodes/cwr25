# Camp Winnarainbow Picture Archive

A modern Django-based photo gallery for Camp Winnarainbow, converted from the original PHP site - 25 years later.

## Quick Start

### 1. Create Virtual Environment

First time setup - create the Python virtual environment:

```bash
flox activate
python -m venv .venv
source .venv/bin/activate
just setup
```

### 2. Configure Environment (Optional)

Copy the example environment file and customize if needed:

```bash
cp .env.example .env
# Edit .env to change settings like PHOTO_SERVER_BASE_URL
```

### 3. Start Server

```bash
just dev
```

### 4. Access the Site

Open your browser to: **http://localhost:8000/**

## Features

- 🔒 Camp trivia authentication
- 🔍 Advanced search (year, session, credit, keywords, media type)
- 🎥 Video support via YouTube
- 🏷️ Keyword tagging system
- ⌨️ Keyboard navigation ([, ], |)
- 📱 Mobile-responsive design
- ♿ Accessible design (WCAG compliant)

## Photo/Video URLs

Photos are served from an external static server (configurable via `PHOTO_SERVER_BASE_URL`):

- Full photos: `{PHOTO_SERVER_BASE_URL}/photos/{year}/{filename}`
- Thumbnails: `{PHOTO_SERVER_BASE_URL}/thumbnails/{year}/{filename}`
- Default: `http://localhost:8080`

Make sure your static photo server is running, or update `PHOTO_SERVER_BASE_URL` in `.env`.

## Database

- **Database:** `db/prod.sqlite` (SQLite3)
- **Tables:** pictures, keyphrases, auth_questions
- **Records:** 6,338 pictures, 9,439 keyphrases, 9 auth questions

## Project Structure

```
campgallery/        # Django project settings
photos/             # Main application
  ├── models.py     # Database models
  ├── views.py      # View functions
  ├── urls.py       # URL routing
  └── templates/    # HTML templates
db/                 # Database files
  ├── prod.sqlite   # Production database
  └── demo.sqlite   # Demo database
.venv/              # Python virtual environment
requirements.txt    # Dependencies
```

## Access Admin Interface

First create a superuser:

```bash
python manage.py createsuperuser
```

Then visit: http://localhost:8000/admin/

## Keyboard Shortcuts

On picture detail pages:

- `[` - Previous photo
- `]` - Next photo
- `|` or `\` - Back to search results


## Tech Stack

- **Backend:** Django 5
- **Database:** SQLite3
- **Python:** 3
- **Styling:** Vanilla CSS (no frameworks)
- **Images:** External static server
