#!/usr/bin/env python
"""
Import data from MySQL dump into Django database
"""
import os
import django
import gzip
import re

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'campgallery.settings')
django.setup()

from photos.models import Picture, Keyphrase, AuthQuestion

def parse_mysql_value(value):
    """Parse a MySQL value"""
    if value == 'NULL' or value is None:
        return None
    # Remove quotes
    if value.startswith("'") and value.endswith("'"):
        value = value[1:-1]
    # Unescape
    value = value.replace("\\'", "'")
    value = value.replace("\\n", "\n")
    value = value.replace("\\r", "\r")
    value = value.replace("\\\\", "\\")
    return value

def extract_insert_data(sql_content, table_name):
    """Extract INSERT data from SQL dump for a specific table"""
    # Find the section for this table - handle both formats with and without column names
    pattern = rf'INSERT INTO `{table_name}`.*?VALUES (.*?);'
    matches = re.findall(pattern, sql_content, re.DOTALL)
    
    all_rows = []
    for match in matches:
        # Parse the rows
        # Rows are in format: (val1,val2,...),(val1,val2,...)
        # We need to carefully parse considering quotes and commas
        rows_text = match.strip()
        
        # Simple approach: split by ),( pattern
        row_strings = re.split(r'\),\(', rows_text)
        
        for i, row_str in enumerate(row_strings):
            # Clean up
            row_str = row_str.strip('()')
            
            # Parse values from this row
            values = []
            current_val = ''
            in_quotes = False
            escape_next = False
            
            for char in row_str:
                if escape_next:
                    current_val += char
                    escape_next = False
                    continue
                
                if char == '\\' and in_quotes:
                    escape_next = True
                    continue
                
                if char == "'" and not escape_next:
                    if not in_quotes:
                        in_quotes = True
                    else:
                        in_quotes = False
                    continue
                
                if char == ',' and not in_quotes:
                    values.append(parse_mysql_value(current_val.strip()))
                    current_val = ''
                    continue
                
                current_val += char
            
            # Don't forget the last value
            if current_val:
                values.append(parse_mysql_value(current_val.strip()))
            
            all_rows.append(values)
    
    return all_rows

print("Loading MySQL dump file...")
with gzip.open('jargon/campgallerySep09.sql.gz', 'rt', encoding='latin1', errors='ignore') as f:
    sql_content = f.read()

print("Importing auth questions...")
auth_rows = extract_insert_data(sql_content, 'auth_questions')
for row in auth_rows:
    if len(row) >= 4:
        AuthQuestion.objects.get_or_create(
            id=int(row[0]),
            defaults={
                'question': row[1],
                'answer2': row[2],
                'answer1': row[3]
            }
        )
print(f"  Imported {len(auth_rows)} auth questions")

print("Importing pictures...")
picture_rows = extract_insert_data(sql_content, 'pictures')
imported = 0
for row in picture_rows:
    if len(row) >= 6:
        try:
            Picture.objects.get_or_create(
                id=int(row[0]),
                defaults={
                    'filename': row[1],
                    'credit': row[2],
                    'campyear': row[3],
                    'campsession': row[4],
                    'youtubeid': row[5]
                }
            )
            imported += 1
            if imported % 100 == 0:
                print(f"  ... {imported} pictures imported")
        except Exception as e:
            print(f"Error importing picture {row[0]}: {e}")
print(f"  Imported {imported} pictures total")

print("Importing keyphrases...")
keyphrase_rows = extract_insert_data(sql_content, 'keyphrases')
imported = 0
for row in keyphrase_rows:
    if len(row) >= 2:
        try:
            picture = Picture.objects.get(id=int(row[0]))
            Keyphrase.objects.get_or_create(
                picture=picture,
                phrase=row[1]
            )
            imported += 1
            if imported % 500 == 0:
                print(f"  ... {imported} keyphrases imported")
        except Picture.DoesNotExist:
            pass
        except Exception as e:
            print(f"Error importing keyphrase: {e}")
print(f"  Imported {imported} keyphrases total")

print("\nImport complete!")
print(f"Total pictures: {Picture.objects.count()}")
print(f"Total keyphrases: {Keyphrase.objects.count()}")
print(f"Total auth questions: {AuthQuestion.objects.count()}")

