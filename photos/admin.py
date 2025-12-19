from django.contrib import admin
from .models import Picture, Keyphrase, AuthQuestion


@admin.register(Picture)
class PictureAdmin(admin.ModelAdmin):
    list_display = ('filename', 'campyear', 'campsession', 'credit', 'is_video')
    list_filter = ('campyear', 'campsession', 'credit')
    search_fields = ('filename', 'credit', 'keyphrases__phrase')
    ordering = ('-campyear', 'filename')
    
    def is_video(self, obj):
        return bool(obj.youtubeid)
    is_video.boolean = True
    is_video.short_description = 'Video?'


@admin.register(Keyphrase)
class KeyphraseAdmin(admin.ModelAdmin):
    list_display = ('phrase', 'picture')
    list_filter = ('phrase',)
    search_fields = ('phrase', 'picture__filename')
    ordering = ('phrase',)


@admin.register(AuthQuestion)
class AuthQuestionAdmin(admin.ModelAdmin):
    list_display = ('question', 'answer1', 'answer2')
    search_fields = ('question',)
