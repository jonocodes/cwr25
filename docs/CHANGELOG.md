# Changelog

## Latest Changes (December 14, 2025)

### Removed
- ❌ **Pillow** dependency removed from `requirements.txt` (not in use)

### Added
- ✅ **Environment variable support** with sensible defaults:
  - `PHOTO_SERVER_BASE_URL` (default: `http://localhost:8080`)
  - `MASTER_PASSWORDS`
  - `DEBUG` (default: `True`)
  - `DJANGO_SECRET_KEY` (auto-generated default)
  - `ALLOWED_HOSTS` (default: `localhost,127.0.0.1`)
- ✅ `.env.example` file for easy configuration
- ✅ `.gitignore` file for proper version control

### Changed
- 🔧 `settings.py` now reads from environment variables with defaults
- 🔧 `models.py` uses `settings.PHOTO_SERVER_BASE_URL` instead of hardcoded URL
- 🔧 `models.py` uses `settings.MASTER_PASSWORDS` instead of hardcoded list
- 📝 Updated `README_DJANGO.md` with configuration section
- 📝 Updated `PROGRESS.md` with configuration details

### Configuration
To customize settings, create a `.env` file:
```bash
cp .env.example .env
# Edit .env with your values
```

Example: Change photo server URL:
```bash
echo "PHOTO_SERVER_BASE_URL=http://photos.example.com:9000" >> .env
```

All changes are backward compatible - the app works with defaults if no `.env` file exists.

