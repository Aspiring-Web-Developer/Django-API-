from django.db import models

# Create your models here.
class Student_Models(models.Model):
    name = models.CharField(max_length=50)
    department = models.CharField(max_length=50)
    marks = models.IntegerField()
    attendance = models.IntegerField()
    year = models.IntegerField()
    