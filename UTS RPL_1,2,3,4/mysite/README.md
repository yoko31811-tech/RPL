# Sistem Coffee Shop (Django)

Project Django untuk sistem pemesanan coffee shop, dengan struktur:

```
mysite/
├── manage.py
├── db.sqlite3
├── requirements.txt
├── mysite/              # konfigurasi project
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── accounts/             # app utama (sesuai ERD)
    ├── migrations/
    │   ├── __init__.py
    │   └── 0001_initial.py
    ├── templates/accounts/
    │   ├── home.html
    │   ├── daftar_pelanggan.html
    │   ├── daftar_pesanan.html
    │   └── detail_pesanan.html
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py
    ├── tests.py
    ├── urls.py
    └── views.py
```

## Model (sesuai ERD)

- **Admin**: `id_admin (PK)`, `nama`, `email`, `password`
- **Pelanggan**: `id_pelanggan (PK)`, `nama`, `email`, `telepon`, `password`
- **Meja**: tabel tambahan (tidak digambar di ERD, tapi dibutuhkan karena
  `id_meja` dipakai sebagai FK di Pesanan). Silakan sesuaikan/hapus jika
  Anda punya definisi meja yang berbeda.
- **Pesanan**: `id_pesanan (PK)`, `id_pelanggan (FK)`, `id_meja (FK)`,
  `id_admin (FK)`, `tanggal_pesan`, `status_pesanan`, `total`

Relasi:
- Admin (1) — (N) Pesanan
- Pelanggan (1) — (N) Pesanan
- Meja (1) — (N) Pesanan

## Cara menjalankan

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Buka http://127.0.0.1:8000/ untuk halaman utama, dan
http://127.0.0.1:8000/admin/ untuk Django admin.

> Catatan: `db.sqlite3` yang disertakan masih kosong. Jalankan
> `python manage.py migrate` untuk membuat tabel-tabelnya.
