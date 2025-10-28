from django.db import models

# Create your models here.
class products(models.Model):
    name = models.CharField(max_length=150)
    price= models.CharField(max_length=30)
    img=models.CharField(max_length=5000)
  

def __str__(self):
    return self.username

