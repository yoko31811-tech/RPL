from django.test import TestCase
from .models import Admin, Pelanggan, Meja, Pesanan


class ModelSmokeTests(TestCase):
    def test_create_pesanan(self):
        admin = Admin.objects.create(
            nama='Admin Satu', email='admin@example.com', password='hashed'
        )
        pelanggan = Pelanggan.objects.create(
            nama='Budi', email='budi@example.com',
            telepon='08123456789', password='hashed'
        )
        meja = Meja.objects.create(nomor_meja='A1', kapasitas=4)
        pesanan = Pesanan.objects.create(
            id_pelanggan=pelanggan,
            id_meja=meja,
            id_admin=admin,
            status_pesanan='menunggu',
            total=50000,
        )
        self.assertEqual(pesanan.id_pelanggan.nama, 'Budi')
        self.assertEqual(pesanan.status_pesanan, 'menunggu')
