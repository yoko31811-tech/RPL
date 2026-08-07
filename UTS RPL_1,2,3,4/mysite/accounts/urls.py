from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('', views.home, name='home'),

    # Pelanggan
    path('pelanggan/', views.daftar_pelanggan, name='daftar_pelanggan'),
    path('pelanggan/tambah/', views.tambah_pelanggan, name='tambah_pelanggan'),
    path('pelanggan/<int:id_pelanggan>/edit/', views.edit_pelanggan, name='edit_pelanggan'),
    path('pelanggan/<int:id_pelanggan>/hapus/', views.hapus_pelanggan, name='hapus_pelanggan'),

    # Meja
    path('meja/', views.daftar_meja, name='daftar_meja'),
    path('meja/tambah/', views.tambah_meja, name='tambah_meja'),
    path('meja/<int:id_meja>/edit/', views.edit_meja, name='edit_meja'),
    path('meja/<int:id_meja>/hapus/', views.hapus_meja, name='hapus_meja'),

    # Admin
    path('admin-data/', views.daftar_admin, name='daftar_admin'),
    path('admin-data/tambah/', views.tambah_admin, name='tambah_admin'),
    path('admin-data/<int:id_admin>/edit/', views.edit_admin, name='edit_admin'),
    path('admin-data/<int:id_admin>/hapus/', views.hapus_admin, name='hapus_admin'),

    # Pesanan
    path('pesanan/', views.daftar_pesanan, name='daftar_pesanan'),
    path('pesanan/tambah/', views.tambah_pesanan, name='tambah_pesanan'),
    path('pesanan/<int:id_pesanan>/', views.detail_pesanan, name='detail_pesanan'),
    path('pesanan/<int:id_pesanan>/edit/', views.edit_pesanan, name='edit_pesanan'),
    path('pesanan/<int:id_pesanan>/hapus/', views.hapus_pesanan, name='hapus_pesanan'),
]
