from rest_framework import serializers
from .models import Director, Movie, Review


# ============================================================
# DirectorSerializer
# ============================================================
class DirectorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = ['id', 'first_name', 'last_name', 'birth_date', 'nationality']


# ============================================================
# MovieSerializer
# ============================================================
class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = [
            'id', 'title', 'description', 'release_year', 'genre', 'rating',
            'director', 'created_at'
        ]


# ============================================================
# ReviewSerializer
# ============================================================
class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['id', 'movie', 'reviewer_name', 'text', 'score', 'created_at']
