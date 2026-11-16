from rest_framework import serializers
from .models import Like

class LikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Like
        read_only_fields = ['author',]
        fields = [
            'id',
            'author',
            'post',
        ]
