from .models import Book_Models
from rest_framework import serializers

class Book_serializer(serializers.ModelSerializer):
    class Meta:
        model = Book_Models
        fields= "__all__"