from django.db import models

# Create your models here.
from django.db import models

class Book(models.Model):

    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    price = models.FloatField()
    published_year = models.IntegerField()

    def __str__(self):
        return self.title