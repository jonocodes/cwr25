# Environment Variables

The application can be configured using environment variables. You can set these in a `.env` file or export them in your shell.

## Configuration Options

### Django Core Settings

| Variable | Description | Default | Example |
|----------|-------------|---------|---------|
| `DEBUG` | Enable debug mode (shows detailed errors) | `True` | `False` for production |
| `DJANGO_SECRET_KEY` | Secret key for cryptographic signing | Auto-generated | Use a strong random string in production |
| `ALLOWED_HOSTS` | Comma-separated list of allowed hostnames | `localhost,127.0.0.1` | `example.com,www.example.com` |

### Database Settings

| Variable | Description | Default | Example |
|----------|-------------|---------|---------|
| `DATABASE_PATH` | Path to SQLite database file (relative to project root) | `db/prod.sqlite` | `db/demo.sqlite` |

### Photo Gallery Settings

| Variable | Description | Default | Example |
|----------|-------------|---------|---------|
| `PHOTO_SERVER_BASE_URL` | Base URL for serving photos and thumbnails | `http://localhost:8080` | `https://photos.example.com` |
| `MASTER_PASSWORDS` | Comma-separated list of passwords that bypass trivia questions | `w1nara1nb0w` | `secret1,secret2,secret3` |

## Usage

### Method 1: Using .env File (Recommended)

Create a `.env` file in the project root:

```bash
# Development settings
DEBUG=True
DATABASE_PATH=db/prod.sqlite
PHOTO_SERVER_BASE_URL=http://localhost:8080
MASTER_PASSWORDS=

# For demo mode
# DATABASE_PATH=db/demo.sqlite
```

The application will automatically load this file on startup.

### Method 2: Environment Variables

Export variables in your shell:

```bash
export DEBUG=False
export DATABASE_PATH=db/prod.sqlite
export PHOTO_SERVER_BASE_URL=http://localhost:8080
export DJANGO_SECRET_KEY=your-secret-key-here
export ALLOWED_HOSTS=example.com,www.example.com
```

### Method 3: Inline (Temporary)

Set variables for a single command:

```bash
DATABASE_PATH=db/demo.sqlite python manage.py runserver
```

## Examples

### Running with Demo Database

```bash
DATABASE_PATH=db/demo.sqlite python manage.py runserver
```

Or in `.env`:
```
DATABASE_PATH=db/demo.sqlite
```

### Production Configuration

```bash
DEBUG=False
DJANGO_SECRET_KEY=<generate-a-strong-secret-key>
ALLOWED_HOSTS=campwinnarainbow.com,www.campwinnarainbow.com
DATABASE_PATH=/var/www/data/production.sqlite
PHOTO_SERVER_BASE_URL=https://photos.campwinnarainbow.com
MASTER_PASSWORDS=secure_admin_password
```

### Using Different Photo Server

```bash
PHOTO_SERVER_BASE_URL=https://cdn.example.com python manage.py runserver
```

## Security Notes

1. **Never commit `.env` to version control** - it's already in `.gitignore`
2. **Generate a strong `DJANGO_SECRET_KEY` for production** - use Django's built-in generator:
   ```python
   python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
   ```
3. **Set `DEBUG=False` in production** - debug mode exposes sensitive information
4. **Change `MASTER_PASSWORDS` in production** - default passwords are public

## Checking Current Configuration

To see what database is being used:

```bash
python manage.py shell
>>> from django.conf import settings
>>> print(settings.DATABASES['default']['NAME'])
>>> print(settings.PHOTO_SERVER_BASE_URL)
```

## Troubleshooting

### Database Not Found

If you get `OperationalError: unable to open database file`:
- Check that `DATABASE_PATH` points to an existing file
- Verify the path is relative to the project root
- Ensure you have read/write permissions

### Photos Not Loading

If photos show as broken images:
- Check that `PHOTO_SERVER_BASE_URL` is correct
- Verify the photo server is running
- Check browser console for 404 errors
- Verify the photo server is serving files at the expected paths

### Configuration Not Loading

If environment variables aren't taking effect:
- Make sure `.env` is in the project root (same directory as `manage.py`)
- Restart the Django server after changing `.env`
- Check for typos in variable names (they're case-sensitive)
- Try setting variables directly: `export VAR=value`

