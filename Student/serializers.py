from rest_framework import serializers
from .models import Student_Models

class Student_Serializers(serializers.ModelSerializer):
    class Meta:
        model = Student_Models
        fields = "__all__"
