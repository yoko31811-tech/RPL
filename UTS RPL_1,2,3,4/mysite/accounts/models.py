from django.db import models
from django.core.validators import MinValueValidator

class Admin(models.Model):
    """Entitas Admin sesuai ERD."""
    id_admin = models.AutoField(primary_key=True)
    nama = models.CharField(max_length=100)
    email = models.EmailField(max_length=100, unique=True)
    password = models.CharField(max_length=128)

    class Meta:
        db_table = 'admin'
        verbose_name = 'Admin'
        verbose_name_plural = 'Admin'

    def __str__(self):
        return self.nama


class Pelanggan(models.Model):
    """Entitas Pelanggan sesuai ERD."""
    id_pelanggan = models.AutoField(primary_key=True)
    nama = models.CharField(max_length=100)
    email = models.EmailField(max_length=100, unique=True)
    telepon = models.CharField(max_length=20)
    password = models.CharField(max_length=128)

    class Meta:
        db_table = 'pelanggan'
        verbose_name = 'Pelanggan'
        verbose_name_plural = 'Pelanggan'

    def __str__(self):
        return self.nama


class Meja(models.Model):
    """
    Entitas Meja.
    Catatan: tidak digambarkan secara eksplisit pada ERD, tetapi
    'id_meja' dipakai sebagai FK pada Pesanan, jadi tabel ini
    ditambahkan agar relasinya valid. Sesuaikan/hapus field jika
    struktur meja Anda berbeda.
    """
    id_meja = models.AutoField(primary_key=True)
    nomor_meja = models.CharField(max_length=10, unique=True)
    kapasitas = models.PositiveIntegerField(default=2)

    class Meta:
        db_table = 'meja'
        verbose_name = 'Meja'
        verbose_name_plural = 'Meja'

    def __str__(self):
        return f'Meja {self.nomor_meja}'


class Pesanan(models.Model):
    """Entitas Pesanan sesuai ERD, dengan relasi:
    - Admin (1) -> Pesanan (N)
    - Pelanggan (1) -> Pesanan (N)
    - Meja (1) -> Pesanan (N)
    """

    STATUS_CHOICES = [
        ('menunggu', 'Menunggu'),
        ('diproses', 'Diproses'),
        ('selesai', 'Selesai'),
        ('dibatalkan', 'Dibatalkan'),
    ]

    id_pesanan = models.AutoField(primary_key=True)
    id_pelanggan = models.ForeignKey(
        Pelanggan, on_delete=models.CASCADE, db_column='id_pelanggan',
        related_name='pesanan_set'
    )
    id_meja = models.ForeignKey(
        Meja, on_delete=models.SET_NULL, db_column='id_meja',
        related_name='pesanan_set', null=True
    )
    id_admin = models.ForeignKey(
        Admin, on_delete=models.SET_NULL, db_column='id_admin',
        related_name='pesanan_set', null=True
    )
    tanggal_pesan = models.DateTimeField(auto_now_add=True)
    status_pesanan = models.CharField(
        max_length=20, choices=STATUS_CHOICES, default='menunggu'
    )
    total = models.IntegerField(validators=[MinValueValidator(1)])

    class Meta:
        db_table = 'pesanan'
        verbose_name = 'Pesanan'
        verbose_name_plural = 'Pesanan'
        ordering = ['-tanggal_pesan']

    def __str__(self):
        return f'Pesanan #{self.id_pesanan} - {self.id_pelanggan.nama}'
