from django.db import models

class Pelanggan(models.Model):
    nama = models.CharField(max_length=100)
    no_hp = models.CharField(max_length=15)
    email = models.EmailField()
    alamat = models.TextField()

    def __str__(self):
        return self.nama