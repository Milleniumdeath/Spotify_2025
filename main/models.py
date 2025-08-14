from datetime import timedelta
from tkinter.constants import CASCADE

from django.db import models

class Singer(models.Model):
    name = models.CharField(max_length=255)
    birthdate = models.DateField(blank=True, null=True)
    country = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Albom(models.Model):
    name = models.CharField(max_length=255)
    created_at = models.DateField(auto_now_add=True)
    image = models.ImageField(upload_to="images/", blank=True, null=True)
    singer = models.ForeignKey(Singer, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

class Song(models.Model):
    name = models.CharField(max_length=255)
    genre = models.CharField(max_length=255)
    duration = models.DurationField()
    audio_file = models.FileField(upload_to="audios/", blank=True, null=True)
    albom = models.ForeignKey(Albom, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

