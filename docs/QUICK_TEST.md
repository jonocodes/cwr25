# Quick Test Guide

## Testing the New Django Gallery

The Django server should now be running at: **http://localhost:8000/**

### Test Checklist

#### 1. Login Page ✓

- [ ] Visit http://localhost:8000/
- [ ] See a camp trivia question with blank to fill
- [ ] Try wrong answer - see error message
- [ ] Enter master password - redirects to home page

#### 2. Home Page ✓

- [ ] See statistics (photo count, video count)
- [ ] See a random featured image
- [ ] See search form with dropdowns for:
  - Years (should show years from database)
  - Sessions
  - Photo credits
  - Keywords
- [ ] Media type radio buttons (both/photos/videos)

#### 3. Search Results ✓

- [ ] Click "Search" without filters - see all photos
- [ ] See grid of thumbnail images
- [ ] Hover over thumbnail - see lift effect and overlay with info
- [ ] Try filtering by year - see only photos from that year
- [ ] Try filtering by keyword - see matching photos
- [ ] See pagination controls at bottom if more than 20 results

#### 4. Picture Detail Page ✓

- [ ] Click on any thumbnail from search results
- [ ] See full-size photo
- [ ] See Previous/Next navigation buttons
- [ ] See photo details (year, session, credit)
- [ ] See existing keywords as colored tags
- [ ] Click "Edit Keywords" - see collapsible form
- [ ] Try keyboard shortcuts:
  - Press `]` - go to next photo
  - Press `[` - go to previous photo
  - Press `|` or `\` - back to results

#### 5. Logout ✓

- [ ] Navigate to http://localhost:8000/logout/
- [ ] Redirected back to login page

### Sample Test Searches

Try these to see different results:

1. **All photos from 2007:**

   - Set Year: 2007
   - Click Search

2. **Videos only:**

   - Select "Videos only" radio button
   - Click Search

3. **By photographer:**

   - Select a name from "Photo Credit"
   - Click Search

4. **By keyword:**
   - Select a keyword from "Keywords" dropdown
   - Click Search

### Expected Behavior

✅ **Login** should require trivia answer
✅ **Search** should return relevant results based on filters
✅ **Grid** should be responsive (resize browser window)
✅ **Navigation** should maintain search context
✅ **Keyboard shortcuts** should work on detail pages
✅ **Forms** should have validation and proper focus states

### Troubleshooting

**If virtual environment doesn't exist:**

```bash
flox activate
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**If server isn't running:**

```bash
flox activate
source .venv/bin/activate
python manage.py runserver
```

**If images don't load:**

- Make sure static photo server is running on port 8080
- Check that image URLs match format: `http://localhost:8080/photos/{year}/{filename}`

**If database is empty:**

```bash
python import_from_mysql.py
```

**To see server errors:**

```bash
tail -f /tmp/django_server.log
```

### Performance Notes

- First page load may be slower (Django startup)
- Subsequent pages should be fast
- Pagination loads 20 items at a time
- Images are lazy-loaded where supported

### Browser Compatibility

Tested design should work in:

- ✅ Chrome/Edge (latest)
- ✅ Firefox (latest)
- ✅ Safari (latest)
- ✅ Mobile browsers (iOS/Android)

### Next Steps

After testing, consider:

1. Adjusting colors/styling to match camp branding
2. Adding more filter options
3. Customizing the trivia questions
4. Setting up production deployment
5. Adding more features from TODO list in PROGRESS.md
