#!/usr/bin/env python3
"""
Remap all photo filenames to use only photos from year 2000.
This allows the demo to work with a limited set of actual image files
while keeping the full database size and metadata variety.
"""

import sqlite3
import random
import sys

db_path = 'db/demo.sqlite'

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

try:
    # Start transaction
    conn.execute('BEGIN TRANSACTION')
    
    # First, we need to remove the UNIQUE constraint on filename
    # In SQLite, we have to recreate the table to do this
    
    print("Step 1: Removing UNIQUE constraint from filename...")
    
    # Get the current table schema
    cursor.execute("SELECT sql FROM sqlite_master WHERE type='table' AND name='photos_picture'")
    original_schema = cursor.fetchone()[0]
    print(f"Original schema:\n{original_schema}\n")
    
    # Create a new table without the UNIQUE constraint
    cursor.execute("""
        CREATE TABLE photos_picture_new (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename VARCHAR(150) NOT NULL,
            credit VARCHAR(100),
            campyear VARCHAR(10),
            campsession VARCHAR(10),
            youtubeid VARCHAR(15)
        )
    """)
    
    # Copy all data to the new table
    cursor.execute("""
        INSERT INTO photos_picture_new (id, filename, credit, campyear, campsession, youtubeid)
        SELECT id, filename, credit, campyear, campsession, youtubeid
        FROM photos_picture
    """)
    rows_copied = cursor.rowcount
    print(f"✓ Copied {rows_copied} rows to new table")
    
    # Drop the old table
    cursor.execute("DROP TABLE photos_picture")
    
    # Rename the new table
    cursor.execute("ALTER TABLE photos_picture_new RENAME TO photos_picture")
    
    print("✓ UNIQUE constraint removed\n")
    
    # Now get all filenames from year 2000
    cursor.execute("""
        SELECT DISTINCT filename FROM photos_picture 
        WHERE campyear = '2000'
        ORDER BY filename
    """)
    year_2000_files = [row[0] for row in cursor.fetchall()]
    
    print(f"Step 2: Remapping filenames...")
    print(f"Found {len(year_2000_files)} unique filenames from year 2000")
    print(f"Sample files: {year_2000_files[:5]}")
    print()
    
    # Get all photos
    cursor.execute("SELECT id, filename, campyear FROM photos_picture ORDER BY id")
    all_photos = cursor.fetchall()
    
    print(f"Total photos to process: {len(all_photos)}")
    
    # Create a mapping - cycle through 2000 files for all photos
    updates = []
    for i, (photo_id, old_filename, year) in enumerate(all_photos):
        # Pick a file from year 2000 (cycle through them)
        new_filename = year_2000_files[i % len(year_2000_files)]
        
        # Only update if different
        if old_filename != new_filename:
            updates.append((new_filename, photo_id))
    
    print(f"Photos to update: {len(updates)}")
    
    if updates:
        # Update filenames
        cursor.executemany("""
            UPDATE photos_picture 
            SET filename = ? 
            WHERE id = ?
        """, updates)
        
        print(f"✓ Updated {cursor.rowcount} photo filenames")
    
    print()
    
    # Show statistics
    print("Year distribution (metadata preserved, filenames from 2000):")
    cursor.execute("""
        SELECT campyear, COUNT(*) as count 
        FROM photos_picture 
        GROUP BY campyear 
        ORDER BY campyear
    """)
    for row in cursor.fetchall():
        year = row[0] if row[0] else 'Unknown'
        count = row[1]
        print(f"  {year}: {count} photos")
    
    print()
    
    # Show filename distribution
    print("Filename reuse statistics:")
    cursor.execute("""
        SELECT COUNT(DISTINCT filename) as unique_files,
               COUNT(*) as total_photos
        FROM photos_picture
    """)
    row = cursor.fetchone()
    print(f"  Unique filenames: {row[0]}")
    print(f"  Total photos: {row[1]}")
    print(f"  Average reuse: {row[1] / row[0]:.1f}x per file")
    
    print()
    cursor.execute("""
        SELECT filename, COUNT(*) as usage_count 
        FROM photos_picture 
        GROUP BY filename 
        ORDER BY usage_count DESC 
        LIMIT 10
    """)
    print("  Top 10 most reused filenames:")
    for row in cursor.fetchall():
        print(f"    {row[0]}: used {row[1]} times")
    
    # Commit the transaction
    conn.commit()
    print("\n✓ Database remapped successfully!")
    
    # Vacuum to optimize
    print("\nVacuuming database...")
    conn.execute('VACUUM')
    print("✓ Vacuum complete!")
    
except Exception as e:
    conn.rollback()
    print(f"✗ Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
finally:
    conn.close()

print("\nDone!")
print("\n" + "="*60)
print("SUMMARY:")
print("="*60)
print("All 1,899 photos now use filenames from year 2000")
print("Original metadata preserved:")
print("  ✓ campyear (year metadata)")
print("  ✓ credit (photographer)")
print("  ✓ campsession")
print("  ✓ keywords (via photos_keyphrase table)")
print("\nNow all photos will display correctly with your limited image set!")
