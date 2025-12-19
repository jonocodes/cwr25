from django.db import models
from django.conf import settings


class Picture(models.Model):
    """Photo or video in the gallery"""
    filename = models.CharField(max_length=150, unique=True)
    credit = models.CharField(max_length=100, blank=True, null=True)
    campyear = models.CharField(max_length=10, blank=True, null=True)
    campsession = models.CharField(max_length=10, blank=True, null=True)
    youtubeid = models.CharField(max_length=15, blank=True, null=True)
    
    class Meta:
        ordering = ['filename']
    
    def __str__(self):
        return self.filename
    
    @property
    def is_video(self):
        """Check if this is a video (has YouTube ID)"""
        return bool(self.youtubeid)
    
    def get_photo_url(self):
        """Get URL for full-size photo"""
        if self.is_video:
            return None
        # Extract year folder from filename (e.g., "2000/photo.jpg" -> "2000")
        base_url = settings.PHOTO_SERVER_BASE_URL
        parts = self.filename.split('/')
        if len(parts) == 2:
            year, filename = parts
            return f"{base_url}/photos/{year}/{filename}"
        return f"{base_url}/photos/{self.filename}"
    
    def get_thumbnail_url(self):
        """Get URL for thumbnail"""
        if self.is_video:
            # Return YouTube thumbnail
            return f"http://img.youtube.com/vi/{self.youtubeid}/default.jpg"
        # Extract year folder from filename
        base_url = settings.PHOTO_SERVER_BASE_URL
        parts = self.filename.split('/')
        if len(parts) == 2:
            year, filename = parts
            return f"{base_url}/thumbnails/{year}/{filename}"
        return f"{base_url}/thumbnails/{self.filename}"


class Keyphrase(models.Model):
    """Keywords/tags for photos"""
    picture = models.ForeignKey(Picture, on_delete=models.CASCADE, related_name='keyphrases')
    phrase = models.CharField(max_length=255)
    
    class Meta:
        unique_together = ['picture', 'phrase']
        ordering = ['phrase']
    
    def __str__(self):
        return f"{self.picture.filename}: {self.phrase}"


class AuthQuestion(models.Model):
    """Camp trivia questions for authentication"""
    question = models.CharField(max_length=200)
    answer1 = models.CharField(max_length=100)
    answer2 = models.CharField(max_length=100, blank=True, null=True)
    
    def __str__(self):
        return self.question
    
    def check_answer(self, answer):
        """Check if the provided answer matches either accepted answer"""
        answer = answer.strip().lower()
        if answer == self.answer1.lower():
            return True
        if self.answer2 and answer == self.answer2.lower():
            return True
        # Master passwords from settings
        master_passwords = [p.lower() for p in settings.MASTER_PASSWORDS]
        if answer in master_passwords:
            return True
        return False
