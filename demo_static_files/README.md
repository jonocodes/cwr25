# Demo Static Files

This directory contains a demo database and limited image collection for demonstrating the Camp Winnarainbow Photo Gallery application.

## Contents

- **`../db/demo.sqlite`** - Demo database with photos from 1986-2005 (located in `db/` directory)
- **`photos/`** - Full-size photos (limited collection: 2000, 2001)
- **`thumbnails/`** - Thumbnail images (limited collection: 2000, 2001)
- **`docker-compose.yml`** - Docker configuration for serving static files

## Database Statistics

**Total photos**: 1,899 (down from 6,338 original)

### Distribution by Year

| Year    | Count |
| ------- | ----- |
| Unknown | 163   |
| 1986    | 1     |
| 1991    | 1     |
| 1992    | 11    |
| 1993    | 24    |
| 1994    | 26    |
| 1995    | 10    |
| 1996    | 2     |
| 1997    | 8     |
| 1999    | 3     |
| 2000    | 29    |
| 2001    | 33    |
| 2002    | 67    |
| 2003    | 266   |
| 2004    | 433   |
| 2005    | 822   |

**Total**: 1,899 photos

## Trimming Process

The database was trimmed to only include photos from **2005 and earlier** to match the available image collection. This process:

1. Deleted 4,439 photos (after 2005)
2. Deleted 5,982 associated keyphrases
3. Vacuumed the database to reclaim space

**Photos deleted**: 4,439 (70% of original)  
**Photos retained**: 1,899 (30% of original)

This keeps a fairly large database for demonstration while limiting it to years with available images.

## Image Collection

Currently only includes photos from:

- **2000**: 29 unique image files

**Important**: All 1,899 photos in the database have been remapped to use only the 29 filenames from year 2000. This means:

- ✅ All photos will display correctly (no broken images)
- ✅ Original metadata is preserved (year, credit, session, keywords)
- ✅ Each of the 29 images is reused approximately 65 times
- ✅ Full database size maintained for realistic demo

### How It Works

The database contains photos from years 1986-2005 with all their original metadata, but all filenames point to the 29 available images from year 2000. For example:

- A photo tagged as "2005" might display using `2000/alexCruz.jpg`
- The year metadata still shows "2005"
- The photographer credit is preserved
- All keywords are maintained

This allows for a full-featured demo without needing the complete image archive.

## Usage

### Option 1: Using Environment Variable (Recommended)

1. Create/edit `.env` in the project root:

```bash
DATABASE_PATH=db/demo.sqlite
```

2. Start the static file server:

```bash
cd demo_static_files
docker-compose up -d
```

3. Run the Django application:

```bash
python manage.py runserver
```

### Option 2: Copy Database

1. Copy `db/demo.sqlite` to `db/prod.sqlite` (or use `DATABASE_PATH` to point to demo)
2. Start the static file server: `docker-compose up` (or use your preferred method)
3. Run the Django application

### Option 3: Temporary Override

Set the database path when running Django:

```bash
DATABASE_PATH=db/demo.sqlite python manage.py runserver
```

## Serving Static Files

The `docker-compose.yml` file provides a simple nginx server for the photos and thumbnails:

```bash
docker-compose up -d
```

This will serve files at:

- Photos: `http://localhost:8080/photos/`
- Thumbnails: `http://localhost:8080/thumbnails/`

Make sure your Django `PHOTO_SERVER_BASE_URL` environment variable is set to `http://localhost:8080`.
