#!/usr/bin/env python3
"""
Trim the demo database to only include photos from 2005 and earlier.
This keeps a fairly large database but limits it to years with available images.
"""

import sqlite3
import sys

def trim_database(db_path):
    """Remove all photos after 2005 and their associated keyphrases"""
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        # Start transaction
        conn.execute('BEGIN TRANSACTION')
        
        # Get count before deletion
        cursor.execute("SELECT COUNT(*) FROM photos_picture")
        total_before = cursor.fetchone()[0]
        print(f"Total photos before: {total_before}")
        
        # Count photos to be deleted
        cursor.execute("""
            SELECT COUNT(*) FROM photos_picture 
            WHERE campyear IS NOT NULL AND CAST(campyear AS INTEGER) > 2005
        """)
        to_delete = cursor.fetchone()[0]
        print(f"Photos to delete (after 2005): {to_delete}")
        
        # Get IDs of photos to delete for keyphrase cleanup
        cursor.execute("""
            SELECT id FROM photos_picture 
            WHERE campyear IS NOT NULL AND CAST(campyear AS INTEGER) > 2005
        """)
        photo_ids = [row[0] for row in cursor.fetchall()]
        
        if photo_ids:
            # Delete associated keyphrases first (foreign key constraint)
            placeholders = ','.join(['?'] * len(photo_ids))
            cursor.execute(f"""
                DELETE FROM photos_keyphrase 
                WHERE picture_id IN ({placeholders})
            """, photo_ids)
            keyphrases_deleted = cursor.rowcount
            print(f"Deleted {keyphrases_deleted} associated keyphrases")
            
            # Delete the photos
            cursor.execute("""
                DELETE FROM photos_picture 
                WHERE campyear IS NOT NULL AND CAST(campyear AS INTEGER) > 2005
            """)
            photos_deleted = cursor.rowcount
            print(f"Deleted {photos_deleted} photos")
        
        # Get count after deletion
        cursor.execute("SELECT COUNT(*) FROM photos_picture")
        total_after = cursor.fetchone()[0]
        print(f"Total photos after: {total_after}")
        
        # Show year distribution after cleanup
        print("\nYear distribution after cleanup:")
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
        sys.exit(1)
    finally:
        conn.close()

if __name__ == '__main__':
    db_path = '../db/demo.sqlite'
    print(f"Trimming {db_path}...")
    print("=" * 60)
    trim_database(db_path)

