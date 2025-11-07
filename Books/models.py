from django.db import models

# Create your models here.

class Book_Models(models.Model):
    title=models.CharField()
    author=models.CharField()
    published_year=models.IntegerField()
    price=models.FloatField()
    stock=models.IntegerField(default=20)


    # def __str__(self):
    #     return f'{self.title}----{self.author}---{self.published_year}----{self.price}----{self.stock}'