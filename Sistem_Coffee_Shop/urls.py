"""
URL configuration for Sistem_Coffee_Shop project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from CoffeeMaster import views

urlpatterns = [

    path('admin/', admin.site.urls),

    # ================= ADMIN =================
    path('data-admin/', views.admin_list),
    path('data-admin/tambah/', views.admin_tambah),
    path('data-admin/<int:id>/', views.admin_detail),
    path('data-admin/<int:id>/edit/', views.admin_edit),
    path('data-admin/<int:id>/hapus/', views.admin_hapus),

    # ================= PELANGGAN =================
    path('pelanggan/', views.pelanggan_list),
    path('pelanggan/tambah/', views.pelanggan_tambah),
    path('pelanggan/<int:id>/', views.pelanggan_detail),
    path('pelanggan/<int:id>/edit/', views.pelanggan_edit),
    path('pelanggan/<int:id>/hapus/', views.pelanggan_hapus),

    # ================= KATEGORI MENU =================
    path('kategori-menu/', views.kategori_list),
    path('kategori-menu/tambah/', views.kategori_tambah),
    path('kategori-menu/<int:id>/', views.kategori_detail),
    path('kategori-menu/<int:id>/edit/', views.kategori_edit),
    path('kategori-menu/<int:id>/hapus/', views.kategori_hapus),

    # ================= MENU =================
    path('menu/', views.menu_list),
    path('menu/tambah/', views.menu_tambah),
    path('menu/<int:id>/', views.menu_detail),
    path('menu/<int:id>/edit/', views.menu_edit),
    path('menu/<int:id>/hapus/', views.menu_hapus),

    # ================= MEJA =================
    path('meja/', views.meja_list),
    path('meja/tambah/', views.meja_tambah),
    path('meja/<int:id>/', views.meja_detail),
    path('meja/<int:id>/edit/', views.meja_edit),
    path('meja/<int:id>/hapus/', views.meja_hapus),

    # ================= PESANAN =================
    path('pesanan/', views.pesanan_list),
    path('pesanan/tambah/', views.pesanan_tambah),
    path('pesanan/<int:id>/', views.pesanan_detail),
    path('pesanan/<int:id>/edit/', views.pesanan_edit),
    path('pesanan/<int:id>/hapus/', views.pesanan_hapus),

    # ================= DETAIL PESANAN =================
    path('detail-pesanan/', views.detailpesanan_list),
    path('detail-pesanan/tambah/', views.detailpesanan_tambah),
    path('detail-pesanan/<int:id>/', views.detailpesanan_detail),
    path('detail-pesanan/<int:id>/edit/', views.detailpesanan_edit),
    path('detail-pesanan/<int:id>/hapus/', views.detailpesanan_hapus),

    # ================= PEMBAYARAN =================
    path('pembayaran/', views.pembayaran_list),
    path('pembayaran/tambah/', views.pembayaran_tambah),
    path('pembayaran/<int:id>/', views.pembayaran_detail),
    path('pembayaran/<int:id>/edit/', views.pembayaran_edit),
    path('pembayaran/<int:id>/hapus/', views.pembayaran_hapus),

    # ================= LAPORAN PENJUALAN =================
    path('laporan/', views.laporan_list),
    path('laporan/tambah/', views.laporan_tambah),
    path('laporan/<int:id>/', views.laporan_detail),
    path('laporan/<int:id>/edit/', views.laporan_edit),
    path('laporan/<int:id>/hapus/', views.laporan_hapus),
]