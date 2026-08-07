from django.db import migrations
from django.contrib.auth.hashers import make_password


def seed_data(apps, schema_editor):
    Admin = apps.get_model('accounts', 'Admin')
    Pelanggan = apps.get_model('accounts', 'Pelanggan')
    Meja = apps.get_model('accounts', 'Meja')

    if not Admin.objects.exists():
        Admin.objects.create(
            nama='Admin Utama',
            email='admin@coffeeshop.com',
            password=make_password('admin123'),
        )

    if not Pelanggan.objects.exists():
        Pelanggan.objects.create(
            nama='Budi Santoso',
            email='budi@example.com',
            telepon='081234567890',
            password=make_password('pelanggan123'),
        )
        Pelanggan.objects.create(
            nama='Siti Aminah',
            email='siti@example.com',
            telepon='081298765432',
            password=make_password('pelanggan123'),
        )

    if not Meja.objects.exists():
        Meja.objects.create(nomor_meja='A1', kapasitas=2)
        Meja.objects.create(nomor_meja='A2', kapasitas=4)
        Meja.objects.create(nomor_meja='B1', kapasitas=6)


def reverse_seed(apps, schema_editor):
    # Data seed bersifat opsional; tidak dihapus otomatis saat rollback
    # supaya tidak menghapus data yang mungkin sudah diubah pengguna.
    pass


class Migration(migrations.Migration):

    dependencies = [
        ('accounts', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(seed_data, reverse_seed),
    ]
