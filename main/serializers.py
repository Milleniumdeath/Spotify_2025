from rest_framework import serializers
from .models import *


class SingerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Singer
        fields = '__all__'

class AlbomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Albom
        fields = '__all__'

class SongSerializer(serializers.ModelSerializer):
    class Meta:
        model = Song
        fields = '__all__'
    def validate_duration(self, value):
        if value > timedelta(minutes=7):
            raise serializers.ValidationError("Qo'shiq davomiyligi 00:07:00 dan oshmasligi kerak!")
        return value

    def validate_audio_file(self, value):
        if not value.name.lower().endswith('.mp3'):
            raise serializers.ValidationError("Faqat .mp3 formatdagi audio faylga ruxsat beriladi!")
        return value