from django.db import models

# Create your models here.
class Pesanan(models.Model):
    nama = models.CharField(max_length=100)
    harga = models.CharField(max_length=10)