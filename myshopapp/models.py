from django.db import models

# Create your models here.

class User(models.Model):
    name=models.CharField(max_length=20)
    email=models.EmailField(unique=True)
    phone=models.CharField(max_length=10)
    password=models.CharField(max_length=20)

class Products(models.Model):
    name=models.CharField(max_length=20)
    price=models.IntegerField()
    description=models.CharField(max_length=200)
    image=models.ImageField(upload_to='products_imgs/')
