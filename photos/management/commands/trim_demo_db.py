#!/usr/bin/env python3
"""
Trim the demo database to only include photos from 2005 and earlier.
"""

import sqlite3
import sys
import os

db_path = 'db/demo.sqlite'

if not os.path.exists(db_path):
    print(f"Error: {db_path} not found")
    sys.exit(1)

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# First, check what tables exist
cursor.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
tables = [row[0] for row in cursor.fetchall()]
print("Tables in database:", tables)
print()

# Check if this is the old format (pictures) or new format (photos_picture)
if 'pictures' in tables:
    picture_table = 'pictures'
    keyphrase_table = 'keyphrases'
elif 'photos_picture' in tables:
    picture_table = 'photos_picture'
    keyphrase_table = 'photos_keyphrase'
else:
    print("Error: Could not find pictures table")
    conn.close()
    sys.exit(1)

print(f"Using table: {picture_table}")
print()

try:
    # Start transaction
    conn.execute('BEGIN TRANSACTION')
    
    # Get count before deletion
    cursor.execute(f"SELECT COUNT(*) FROM {picture_table}")
    total_before = cursor.fetchone()[0]
    print(f"Total photos before: {total_before}")
    
    # Count photos to be deleted
    cursor.execute(f"""
        SELECT COUNT(*) FROM {picture_table}
        WHERE campyear IS NOT NULL AND CAST(campyear AS INTEGER) > 2005
    """)
    to_delete = cursor.fetchone()[0]
    print(f"Photos to delete (after 2005): {to_delete}")
    
    # Get IDs of photos to delete
    if picture_table == 'pictures':
        cursor.execute(f"""
            SELECT id FROM {picture_table}
            WHERE campyear IS NOT NULL AND CAST(campyear AS INTEGER) > 2005
        """)
    else:
        cursor.execute(f"""
            SELECT id FROM {picture_table}
            WHERE campyear IS NOT NULL AND CAST(campyear AS INTEGER) > 2005
        """)
    photo_ids = [row[0] for row in cursor.fetchall()]
    
    if photo_ids:
        # Delete associated keyphrases first
        if keyphrase_table in tables:
            placeholders = ','.join(['?'] * len(photo_ids))
            if picture_table == 'pictures':
                cursor.execute(f"""
                    DELETE FROM {keyphrase_table}
                    WHERE picture_id IN ({placeholders})
                """, photo_ids)
            else:
                cursor.execute(f"""
                    DELETE FROM {keyphrase_table}
                    WHERE picture_id IN ({placeholders})
                """, photo_ids)
            keyphrases_deleted = cursor.rowcount
            print(f"Deleted {keyphrases_deleted} associated keyphrases")
        
        # Delete the photos
        cursor.execute(f"""
            DELETE FROM {picture_table}
            WHERE campyear IS NOT NULL AND CAST(campyear AS INTEGER) > 2005
        """)
        photos_deleted = cursor.rowcount
        print(f"Deleted {photos_deleted} photos")
    
    # Get count after deletion
    cursor.execute(f"SELECT COUNT(*) FROM {picture_table}")
    total_after = cursor.fetchone()[0]
    print(f"Total photos after: {total_after}")
    print()
    
    # Show year distribution after cleanup
    print("Year distribution after cleanup:")
    cursor.execute(f"""
        SELECT campyear, COUNT(*) as count
        FROM {picture_table}
        GROUP BY campyear
        ORDER BY campyear
    """)
    for row in cursor.fetchall():
        year = row[0] if row[0] else 'Unknown'
        count = row[1]
        print(f"  {year}: {count} photos")
    
    # Commit the transaction
    conn.commit()
    print("\n✓ Database trimmed successfully!")
    
    # Vacuum to reclaim space
    print("\nVacuuming database to reclaim space...")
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

