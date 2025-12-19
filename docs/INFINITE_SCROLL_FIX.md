# Infinite Scroll Fix - December 15, 2025

## Problem

The infinite scroll was loading all remaining pages at once after scrolling past the first page, instead of loading them one at a time as needed.

## Root Cause

The HTMX configuration had several issues:

1. **No delay**: The `hx-trigger="revealed"` was firing immediately, causing rapid successive loads
2. **Wrong swap strategy**: Using `hx-swap="beforeend"` with `hx-target="#photo-grid"` was appending all content at once
3. **Missing trigger replacement**: The infinite scroll trigger wasn't being replaced with each load, so it kept firing

## Solution

### 1. Removed Delay (was causing issues)

```html
hx-trigger="revealed"
```

The `revealed` trigger fires when the element scrolls into view. Initially tried adding a delay, but it prevented pages from loading at all.

### 2. Fixed Swap Strategy

Changed from:

```html
hx-target="#photo-grid" hx-swap="beforeend" hx-select=".photo-item"
```

To:

```html
hx-swap="afterend" hx-select="#photo-grid > .photo-item, #infinite-scroll-trigger"
```

**Key changes**:

- `afterend` replaces the trigger element itself (not targeting a separate container)
- Selecting **both** `.photo-item` AND `#infinite-scroll-trigger` ensures:
  - Photos are added to the grid
  - The trigger is replaced with a new one pointing to the next page

### 3. How It Works Now

1. User scrolls to bottom and the trigger becomes visible
2. HTMX immediately makes the request for the next page
3. Server returns next page with:
   - 24 new photo items
   - A new infinite scroll trigger (pointing to page N+1)
4. The old trigger is replaced with:
   - The 24 new photos (inserted before the trigger)
   - The new trigger (for the next page)
5. Process repeats when user scrolls to the new trigger

This creates a proper "one page at a time" infinite scroll experience!

## Updated Tests

### Test Data Expanded

- Changed from 30 photos (2 pages) to **100 photos (5 pages)**
- This better tests the pagination logic across multiple pages

### New Test Added

```python
def test_multiple_pages_sequential(self):
    """Test that multiple pages can be loaded sequentially"""
    for page_num in range(1, 5):
        # Load pages 1-4 in sequence
        ...
```

### Test Results

```
Ran 9 tests in 0.255s
OK ✅
```

All infinite scroll tests pass, including:

- First page loading (24 photos)
- Subsequent pages (24 photos each)
- Last page (4 photos remaining)
- Sequential multi-page loading
- Filter preservation across pages
- Invalid page handling

## Files Modified

1. **`photos/templates/photos/search.html`**

   - Updated `#infinite-scroll-trigger` HTMX attributes
   - Added CSS animation for loading indicator
   - Added min-height to trigger element

2. **`photos/templates/photos/partials/infinite_scroll_trigger.html`**

   - Same HTMX updates as search.html
   - Used in both initial page and subsequent loads

3. **`photos/tests.py`**
   - Expanded test data from 30 to 100 photos
   - Updated pagination assertions for 5 pages
   - Added `test_multiple_pages_sequential()`

## User Experience

### Before

- Scroll past first page → All remaining pages load at once
- Network spam with multiple simultaneous requests
- No visual feedback during loading

### After ✅

- Scroll to bottom → Load next 24 photos
- One page loads at a time (trigger replacement prevents multiple loads)
- Smooth "Loading more photos..." indicator with pulse animation
- Clean network usage (one request per page)
- Proper "end of results" message when done

## Technical Details

### HTMX Attributes Explained

```html
<div
  id="infinite-scroll-trigger"
  hx-get="/search/?campyear=2020&page=2"
  hx-trigger="revealed delay:500ms"
  hx-swap="afterend"
  hx-select="#photo-grid > .photo-item, #infinite-scroll-trigger"
></div>
```

- **`hx-get`**: URL for next page (preserves filters)
- **`hx-trigger="revealed"`**: Fires when element scrolls into view
- **`hx-swap="afterend"`**: Inserts response after the trigger element
- **`hx-select`**: Extracts only photos and new trigger from response

### Why This Works

Each response includes:

1. Photo items with class `.photo-item`
2. A new `#infinite-scroll-trigger` div

When swapped using `afterend`, the structure becomes:

```
<div id="photo-grid">
  [existing 24 photos from page 1]
  [NEW 24 photos from page 2]  ← inserted
</div>
[NEW trigger for page 3]  ← replaces old trigger
```

The cycle continues until `page_obj.has_next` is False, then the trigger is replaced with "end of results" message.

## Performance

- **Before**: All 100 photos loaded in rapid succession
- **After**: 24 photos per visible screen, loaded on-demand
- **Network**: Reduced from N simultaneous requests to sequential requests (one at a time)
- **User experience**: Smooth, predictable scrolling with visual feedback

## Note on Delay

Initially attempted to add `delay:500ms` to the trigger to slow down loading, but this caused the infinite scroll to stop working entirely. The trigger replacement mechanism itself prevents multiple simultaneous loads, so no additional delay is needed.
