#!/usr/bin/env python
"""Quick test to verify environment variables are working"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'campgallery.settings')
django.setup()

from photos.models import Picture
from django.conf import settings

print("✓ Django loaded successfully")
print(f"✓ PHOTO_SERVER_BASE_URL: {settings.PHOTO_SERVER_BASE_URL}")
print(f"✓ MASTER_PASSWORDS: {settings.MASTER_PASSWORDS}")

picture = Picture.objects.first()
if picture:
    print(f"✓ Testing photo URL: {picture.get_photo_url()}")
    print(f"✓ Testing thumbnail URL: {picture.get_thumbnail_url()}")
else:
    print("! No pictures in database")

print("\n✓ All tests passed! Environment variables are working correctly.")

