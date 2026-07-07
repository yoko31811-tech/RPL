from django.shortcuts import render
from django.http import HttpResponse
from .models import Pelanggan
from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

# ==========================
# ADMIN
# ==========================
def admin_list(request):
    return HttpResponse("Halaman Data Admin")

def admin_tambah(request):
    return HttpResponse("Halaman Tambah Admin")

def admin_detail(request, id):
    return HttpResponse(f"Detail Admin {id}")

def admin_edit(request, id):
    return HttpResponse(f"Edit Admin {id}")

def admin_hapus(request, id):
    return HttpResponse(f"Hapus Admin {id}")


# ==========================
# PELANGGAN
# ==========================
def pelanggan_list(request):
    return HttpResponse("Halaman Data Pelanggan")

def pelanggan_tambah(request):
    return HttpResponse("Tambah Pelanggan")

def pelanggan_detail(request, id):
    return HttpResponse(f"Detail Pelanggan {id}")

def pelanggan_edit(request, id):
    return HttpResponse(f"Edit Pelanggan {id}")

def pelanggan_hapus(request, id):
    return HttpResponse(f"Hapus Pelanggan {id}")


# ==========================
# KATEGORI MENU
# ==========================
def kategori_list(request):
    return HttpResponse("Data Kategori Menu")

def kategori_tambah(request):
    return HttpResponse("Tambah Kategori Menu")

def kategori_detail(request, id):
    return HttpResponse(f"Detail Kategori {id}")

def kategori_edit(request, id):
    return HttpResponse(f"Edit Kategori {id}")

def kategori_hapus(request, id):
    return HttpResponse(f"Hapus Kategori {id}")


# ==========================
# MENU
# ==========================
def menu_list(request):
    return HttpResponse("Data Menu")

def menu_tambah(request):
    return HttpResponse("Tambah Menu")

def menu_detail(request, id):
    return HttpResponse(f"Detail Menu {id}")

def menu_edit(request, id):
    return HttpResponse(f"Edit Menu {id}")

def menu_hapus(request, id):
    return HttpResponse(f"Hapus Menu {id}")


# ==========================
# MEJA
# ==========================
def meja_list(request):
    return HttpResponse("Data Meja")

def meja_tambah(request):
    return HttpResponse("Tambah Meja")

def meja_detail(request, id):
    return HttpResponse(f"Detail Meja {id}")

def meja_edit(request, id):
    return HttpResponse(f"Edit Meja {id}")

def meja_hapus(request, id):
    return HttpResponse(f"Hapus Meja {id}")


# ==========================
# PESANAN
# ==========================
def pesanan_list(request):
    return HttpResponse("Data Pesanan")

def pesanan_tambah(request):
    return HttpResponse("Tambah Pesanan")

def pesanan_detail(request, id):
    return HttpResponse(f"Detail Pesanan {id}")

def pesanan_edit(request, id):
    return HttpResponse(f"Edit Pesanan {id}")

def pesanan_hapus(request, id):
    return HttpResponse(f"Hapus Pesanan {id}")


# ==========================
# DETAIL PESANAN
# ==========================
def detailpesanan_list(request):
    return HttpResponse("Data Detail Pesanan")

def detailpesanan_tambah(request):
    return HttpResponse("Tambah Detail Pesanan")

def detailpesanan_detail(request, id):
    return HttpResponse(f"Detail Detail Pesanan {id}")

def detailpesanan_edit(request, id):
    return HttpResponse(f"Edit Detail Pesanan {id}")

def detailpesanan_hapus(request, id):
    return HttpResponse(f"Hapus Detail Pesanan {id}")


# ==========================
# PEMBAYARAN
# ==========================
def pembayaran_list(request):
    return HttpResponse("Data Pembayaran")

def pembayaran_tambah(request):
    return HttpResponse("Tambah Pembayaran")

def pembayaran_detail(request, id):
    return HttpResponse(f"Detail Pembayaran {id}")

def pembayaran_edit(request, id):
    return HttpResponse(f"Edit Pembayaran {id}")

def pembayaran_hapus(request, id):
    return HttpResponse(f"Hapus Pembayaran {id}")


# ==========================
# LAPORAN PENJUALAN
# ==========================
def laporan_list(request):
    return HttpResponse("Data Laporan Penjualan")

def laporan_tambah(request):
    return HttpResponse("Tambah Laporan")

def laporan_detail(request, id):
    return HttpResponse(f"Detail Laporan {id}")

def laporan_edit(request, id):
    return HttpResponse(f"Edit Laporan {id}")

def laporan_hapus(request, id):
    return HttpResponse(f"Hapus Laporan {id}")