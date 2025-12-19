# Design Showcase - Django Photo Gallery

## Overview

Modern, accessible designs for the Camp Winnarainbow Picture Archive.

## 1. Login Page (`/`)

### Design Features

- **Clean, centered layout** with white container on subtle gray background
- **Featured camp photo** from archive as visual interest
- **Trivia question** with fill-in-the-blank format (uses `%%` placeholder)
- **Red accent color** (#e74c3c) matching camp branding
- **Helpful hint** shown at bottom for first-time visitors
- **Accessible form** with proper labels and focus states

### User Experience

- Question rotates on each visit
- Incorrect answers show friendly error message
- Accepts alternate spellings (answer1 and answer2)
- Master password always works
- Link to official camp website provided

---

## 2. Home/Search Page (`/home/`)

### Design Features

- **Statistics cards** showing photo/video counts in red boxes
- **Random featured image** displayed prominently
- **Comprehensive search form** in light gray panel:
  - Year dropdown (sorted newest first)
  - Session dropdown
  - Photo credit dropdown
  - Keywords dropdown (from existing tags)
  - Media type radio buttons (both/photos/videos)
- **Information section** explaining how to contribute

### Layout

- Responsive grid for statistics
- Max-width container (1200px) for readability
- Ample whitespace and padding
- Clear hierarchy with headings

### Accessibility

- All form fields properly labeled
- Semantic HTML structure
- Focus indicators on interactive elements
- High contrast text

---

## 3. Search Results Page (`/search/`)

### Design Features

- **Results counter** showing "X-Y of Z results"
- **Responsive grid layout**:
  - Desktop: 5-6 items per row
  - Tablet: 3-4 items per row
  - Mobile: 2-3 items per row
- **Thumbnail cards** with:
  - Square aspect ratio (1:1)
  - Hover effect: lift and shadow
  - Video badge for video content (red "VIDEO" label)
  - Overlay with metadata (year, session, credit) on hover
- **Pagination controls**: First/Previous/Current/Next/Last
- **Back to Search button** at top

### User Experience

- 20 items per page for optimal loading
- Smooth hover transitions
- Clear visual feedback
- No results state with helpful icon and message
- Maintains search parameters in pagination

### Accessibility

- Images have descriptive alt text
- Grid uses role="list" and role="listitem"
- Pagination with aria-labels
- Current page marked with aria-current="page"

---

## 4. Picture Detail Page (`/picture/{filename}/`)

### Design Features

- **Full-size image display** centered with shadow
- **Video embedding** for YouTube content (16:9 responsive)
- **Navigation bar** with:
  - Previous/Next buttons
  - Back to Results button
  - Position counter ("Photo X of Y")
- **Keyboard shortcuts reminder** in blue info box
- **Metadata panel** showing:
  - Year, session, credit
  - Media type
- **Keyword section** with:
  - Colored tag pills for each keyword
  - Collapsible editor (details/summary element)
  - One keyword per line format
  - Update button

### Layout

- Image in centered container with gray background
- Info grid (2 columns) for metadata
- Clean typography hierarchy
- Generous spacing

### User Experience

- Previous/Next navigation buttons (disabled when at ends)
- Keyboard shortcuts: `[` previous, `]` next, `|` back
- Keywords display as colorful tags
- Easy keyword editing with collapsible form
- Saves and reloads page on update

### Accessibility

- Semantic HTML (main, nav, details/summary)
- Skip link support
- Focus management
- Keyboard navigation fully functional
- Alt text on images with context

---

## Design System

### Colors

- **Primary (Camp Red):** #e74c3c
- **Primary Hover:** #c0392b
- **Secondary (Blue):** #3498db
- **Secondary Hover:** #2980b9
- **Text:** #333
- **Text Light:** #666, #999
- **Background:** #f5f5f5
- **Card Background:** white
- **Panel Background:** #f8f8f8
- **Border:** #ddd, #eee
- **Error:** #fee background, #e74c3c border
- **Success:** #efe background, #27ae60 border

### Typography

- **Font Stack:** System fonts (-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, etc.)
- **Base Size:** 16px (1em)
- **Line Height:** 1.6
- **Headings:**
  - H1: 2.5em
  - H2: 1.8em
  - H3: 1.4em

### Spacing

- **Container Padding:** 30px (20px mobile)
- **Section Margins:** 20-40px
- **Form Gaps:** 20px
- **Element Padding:** 10-15px

### Components

- **Buttons:** Rounded (5px), padded (12px 24px), colored with hover states
- **Inputs:** 2px border, rounded (5px), focus state with red border
- **Cards:** Rounded (8px), subtle shadow
- **Grid:** CSS Grid with auto-fit and minmax for responsiveness

### Responsive Breakpoints

- **Mobile:** < 480px (2 columns)
- **Tablet:** 481-768px (3-4 columns)
- **Desktop:** > 768px (5-6 columns)

---

## Accessibility Features

### WCAG Compliance

✅ Semantic HTML5 elements
✅ Proper heading hierarchy
✅ Alt text on all images
✅ Form labels on all inputs
✅ Focus indicators (3px blue outline)
✅ Keyboard navigation
✅ ARIA labels and roles
✅ High contrast text
✅ Responsive/scalable design

### Keyboard Navigation

- Tab through all interactive elements
- Enter to submit forms
- Space to toggle checkboxes/radio
- `[` `]` `|` for photo navigation
- Escape to close (if modals added)

### Screen Reader Support

- Semantic HTML structure
- ARIA labels on navigation
- Alt text with context
- Form field descriptions
- Status messages for errors

---

## Comparison to Original PHP Site

| Feature       | Original PHP    | New Django             |
| ------------- | --------------- | ---------------------- |
| Layout        | Tables          | CSS Grid               |
| Styling       | Inline styles   | Modern CSS             |
| Colors        | Black bg, basic | White bg, red accent   |
| Mobile        | Not responsive  | Fully responsive       |
| Forms         | Basic           | Modern with validation |
| Images        | Mixed sizes     | Consistent grid        |
| Navigation    | Basic links     | Full keyboard support  |
| Accessibility | Minimal         | WCAG compliant         |
| Code          | Spaghetti PHP   | Clean Django MVC       |

---

## Key Improvements

1. **Modern Design Language**

   - Clean, minimal aesthetic
   - Consistent spacing and typography
   - Professional color scheme
   - Smooth animations and transitions

2. **Better User Experience**

   - Intuitive navigation
   - Clear feedback on actions
   - Helpful empty states
   - Responsive to all devices

3. **Accessibility First**

   - Keyboard navigation throughout
   - Screen reader friendly
   - High contrast
   - Semantic markup

4. **Performance**

   - Lazy loading images
   - Pagination for large result sets
   - Efficient database queries
   - Minimal JavaScript

5. **Maintainability**
   - Clean separation of concerns
   - Standard Django patterns
   - Reusable templates
   - Well-documented code
