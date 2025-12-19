"""
Import data from MySQL dump file into Django models
"""
import re
import gzip
from django.core.management.base import BaseCommand
from photos.models import Picture, Keyphrase, AuthQuestion


class Command(BaseCommand):
    help = 'Import data from MySQL dump file'

    def add_arguments(self, parser):
        parser.add_argument('dumpfile', type=str, help='Path to SQL dump file (.sql or .sql.gz)')

    def handle(self, *args, **options):
        dumpfile = options['dumpfile']
        
        self.stdout.write(f'Importing data from {dumpfile}...')
        
        # Read the dump file
        if dumpfile.endswith('.gz'):
            with gzip.open(dumpfile, 'rt', encoding='latin1') as f:
                content = f.read()
        else:
            with open(dumpfile, 'r', encoding='latin1') as f:
                content = f.read()
        
        # Import auth questions
        self.import_auth_questions(content)
        
        # Import pictures
        self.import_pictures(content)
        
        # Import keyphrases
        self.import_keyphrases(content)
        
        self.stdout.write(self.style.SUCCESS('Data import complete!'))

    def import_auth_questions(self, content):
        """Import authentication questions"""
        # Find INSERT statements for auth_questions table
        pattern = r"INSERT INTO `auth_questions` VALUES \((.*?)\);"
        matches = re.findall(pattern, content)
        
        count = 0
        for match in matches:
            # Parse the values
            parts = self.parse_insert_values(match)
            if len(parts) >= 4:
                question_id, question, answer2, answer1 = parts[0], parts[1], parts[2], parts[3]
                AuthQuestion.objects.get_or_create(
                    id=int(question_id),
                    defaults={
                        'question': question,
                        'answer1': answer1,
                        'answer2': answer2
                    }
                )
                count += 1
        
        self.stdout.write(f'  Imported {count} auth questions')

    def import_pictures(self, content):
        """Import pictures"""
        # Find all INSERT statements for pictures table
        pattern = r"INSERT INTO `pictures` VALUES \((.*?)\);"
        matches = re.findall(pattern, content, re.DOTALL)
        
        count = 0
        for match in matches:
            # Split by "),(" to handle multiple rows in one INSERT
            rows = match.split('),(')
            for row in rows:
                row = row.strip('()')
                parts = self.parse_insert_values(row)
                if len(parts) >= 6:
                    pic_id, filename, credit, campyear, campsession, youtubeid = parts[:6]
                    Picture.objects.get_or_create(
                        id=int(pic_id),
                        defaults={
                            'filename': filename,
                            'credit': credit if credit != 'NULL' else None,
                            'campyear': campyear if campyear != 'NULL' else None,
                            'campsession': campsession if campsession != 'NULL' else None,
                            'youtubeid': youtubeid if youtubeid != 'NULL' else None
                        }
                    )
                    count += 1
        
        self.stdout.write(f'  Imported {count} pictures')

    def import_keyphrases(self, content):
        """Import keyphrases"""
        # Find all INSERT statements for keyphrases table
        pattern = r"INSERT INTO `keyphrases` VALUES \((.*?)\);"
        matches = re.findall(pattern, content, re.DOTALL)
        
        count = 0
        for match in matches:
            # Split by "),(" to handle multiple rows in one INSERT
            rows = match.split('),(')
            for row in rows:
                row = row.strip('()')
                parts = self.parse_insert_values(row)
                if len(parts) >= 2:
                    picture_id, phrase = parts[:2]
                    try:
                        picture = Picture.objects.get(id=int(picture_id))
                        Keyphrase.objects.get_or_create(
                            picture=picture,
                            phrase=phrase
                        )
                        count += 1
                    except Picture.DoesNotExist:
                        pass  # Skip keyphrases for missing pictures
        
        self.stdout.write(f'  Imported {count} keyphrases')

    def parse_insert_values(self, values_str):
        """Parse a string of comma-separated values from an INSERT statement"""
        result = []
        current = ''
        in_quotes = False
        escape_next = False
        
        for char in values_str:
            if escape_next:
                current += char
                escape_next = False
                continue
                
            if char == '\\':
                escape_next = True
                continue
                
            if char == "'" and not escape_next:
                in_quotes = not in_quotes
                continue
                
            if char == ',' and not in_quotes:
                result.append(current.strip())
                current = ''
                continue
                
            current += char
        
        # Add the last value
        if current:
            result.append(current.strip())
        
        # Clean up NULL values
        return [val if val != 'NULL' else None for val in result]

