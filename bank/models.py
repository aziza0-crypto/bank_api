from django.db import models

# Create your models here.

class Check(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=50)
    account = models.IntegerField()
    money = models.IntegerField()

    def __str__(self):
        return self.title