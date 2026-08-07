from django.contrib import admin
from .models import Admin, Pelanggan, Meja, Pesanan

admin.site.site_header = 'SISTEM COFFEE SHOP'
admin.site.site_title = 'Sistem Coffee Shop'
admin.site.index_title = 'Administrasi Sistem Coffee Shop'


@admin.register(Admin)
class AdminModelAdmin(admin.ModelAdmin):
    list_display = ('id_admin', 'nama', 'email')
    search_fields = ('nama', 'email')


@admin.register(Pelanggan)
class PelangganAdmin(admin.ModelAdmin):
    list_display = ('id_pelanggan', 'nama', 'email', 'telepon')
    search_fields = ('nama', 'email', 'telepon')


@admin.register(Meja)
class MejaAdmin(admin.ModelAdmin):
    list_display = ('id_meja', 'nomor_meja', 'kapasitas')


@admin.register(Pesanan)
class PesananAdmin(admin.ModelAdmin):
    list_display = (
        'id_pesanan', 'id_pelanggan', 'id_meja', 'id_admin',
        'tanggal_pesan', 'status_pesanan', 'total',
    )
    list_filter = ('status_pesanan',)
    search_fields = ('id_pelanggan__nama',)
