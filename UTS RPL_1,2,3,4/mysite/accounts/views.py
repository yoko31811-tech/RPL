from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.hashers import make_password
from .models import Admin, Pelanggan, Meja, Pesanan
from .forms import PesananForm, PelangganForm, MejaForm, AdminForm


def home(request):
    """Halaman utama Sistem Coffee Shop."""
    return render(request, 'accounts/home.html')


# ---------- PELANGGAN ----------

def daftar_pelanggan(request):
    pelanggan_list = Pelanggan.objects.all()
    return render(request, 'accounts/daftar_pelanggan.html', {
        'pelanggan_list': pelanggan_list
    })


def tambah_pelanggan(request):
    if request.method == 'POST':
        form = PelangganForm(request.POST)
        if form.is_valid():
            pelanggan = form.save(commit=False)
            pelanggan.password = make_password(form.cleaned_data['password'])
            pelanggan.save()
            messages.success(request, f'Pelanggan "{pelanggan.nama}" berhasil ditambahkan.')
            return redirect('accounts:daftar_pelanggan')
    else:
        form = PelangganForm()
    return render(request, 'accounts/tambah_pelanggan.html', {'form': form})


def edit_pelanggan(request, id_pelanggan):
    pelanggan = get_object_or_404(Pelanggan, pk=id_pelanggan)
    if request.method == 'POST':
        form = PelangganForm(request.POST, instance=pelanggan)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.password = make_password(form.cleaned_data['password'])
            obj.save()
            messages.success(request, f'Pelanggan "{obj.nama}" berhasil diperbarui.')
            return redirect('accounts:daftar_pelanggan')
    else:
        form = PelangganForm(instance=pelanggan)
    return render(request, 'accounts/tambah_pelanggan.html', {'form': form, 'pelanggan': pelanggan})


def hapus_pelanggan(request, id_pelanggan):
    pelanggan = get_object_or_404(Pelanggan, pk=id_pelanggan)
    if request.method == 'POST':
        pelanggan.delete()
        messages.success(request, f'Pelanggan "{pelanggan.nama}" berhasil dihapus.')
        return redirect('accounts:daftar_pelanggan')
    return render(request, 'accounts/hapus_pelanggan.html', {'pelanggan': pelanggan})


# ---------- MEJA ----------

def daftar_meja(request):
    meja_list = Meja.objects.all()
    return render(request, 'accounts/daftar_meja.html', {'meja_list': meja_list})


def tambah_meja(request):
    if request.method == 'POST':
        form = MejaForm(request.POST)
        if form.is_valid():
            meja = form.save()
            messages.success(request, f'Meja "{meja.nomor_meja}" berhasil ditambahkan.')
            return redirect('accounts:daftar_meja')
    else:
        form = MejaForm()
    return render(request, 'accounts/tambah_meja.html', {'form': form})


def edit_meja(request, id_meja):
    meja = get_object_or_404(Meja, pk=id_meja)
    if request.method == 'POST':
        form = MejaForm(request.POST, instance=meja)
        if form.is_valid():
            form.save()
            messages.success(request, f'Meja "{meja.nomor_meja}" berhasil diperbarui.')
            return redirect('accounts:daftar_meja')
    else:
        form = MejaForm(instance=meja)
    return render(request, 'accounts/tambah_meja.html', {'form': form, 'meja': meja})


def hapus_meja(request, id_meja):
    meja = get_object_or_404(Meja, pk=id_meja)
    if request.method == 'POST':
        meja.delete()
        messages.success(request, f'Meja "{meja.nomor_meja}" berhasil dihapus.')
        return redirect('accounts:daftar_meja')
    return render(request, 'accounts/hapus_meja.html', {'meja': meja})


# ---------- ADMIN ----------

def daftar_admin(request):
    admin_list = Admin.objects.all()
    return render(request, 'accounts/daftar_admin.html', {'admin_list': admin_list})


def tambah_admin(request):
    if request.method == 'POST':
        form = AdminForm(request.POST)
        if form.is_valid():
            admin = form.save(commit=False)
            admin.password = make_password(form.cleaned_data['password'])
            admin.save()
            messages.success(request, f'Admin "{admin.nama}" berhasil ditambahkan.')
            return redirect('accounts:daftar_admin')
    else:
        form = AdminForm()
    return render(request, 'accounts/tambah_admin.html', {'form': form})


def edit_admin(request, id_admin):
    admin = get_object_or_404(Admin, pk=id_admin)
    if request.method == 'POST':
        form = AdminForm(request.POST, instance=admin)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.password = make_password(form.cleaned_data['password'])
            obj.save()
            messages.success(request, f'Admin "{obj.nama}" berhasil diperbarui.')
            return redirect('accounts:daftar_admin')
    else:
        form = AdminForm(instance=admin)
    return render(request, 'accounts/tambah_admin.html', {'form': form, 'admin_obj': admin})


def hapus_admin(request, id_admin):
    admin = get_object_or_404(Admin, pk=id_admin)
    if request.method == 'POST':
        admin.delete()
        messages.success(request, f'Admin "{admin.nama}" berhasil dihapus.')
        return redirect('accounts:daftar_admin')
    return render(request, 'accounts/hapus_admin.html', {'admin_obj': admin})


# ---------- PESANAN ----------

def daftar_pesanan(request):
    pesanan_list = Pesanan.objects.select_related(
        'id_pelanggan', 'id_meja', 'id_admin'
    ).all()
    return render(request, 'accounts/daftar_pesanan.html', {
        'pesanan_list': pesanan_list
    })


def detail_pesanan(request, id_pesanan):
    pesanan = get_object_or_404(Pesanan, pk=id_pesanan)
    return render(request, 'accounts/detail_pesanan.html', {
        'pesanan': pesanan
    })


def tambah_pesanan(request):
    if request.method == 'POST':
        form = PesananForm(request.POST)
        if form.is_valid():
            pesanan = form.save()
            messages.success(request, f'Pesanan #{pesanan.id_pesanan} berhasil ditambahkan.')
            return redirect('accounts:daftar_pesanan')
    else:
        form = PesananForm()
    return render(request, 'accounts/tambah_pesanan.html', {'form': form})


def edit_pesanan(request, id_pesanan):
    pesanan = get_object_or_404(Pesanan, pk=id_pesanan)
    if request.method == 'POST':
        form = PesananForm(request.POST, instance=pesanan)
        if form.is_valid():
            form.save()
            messages.success(request, f'Pesanan #{pesanan.id_pesanan} berhasil diperbarui.')
            return redirect('accounts:daftar_pesanan')
    else:
        form = PesananForm(instance=pesanan)
    return render(request, 'accounts/tambah_pesanan.html', {'form': form, 'pesanan': pesanan})


def hapus_pesanan(request, id_pesanan):
    pesanan = get_object_or_404(Pesanan, pk=id_pesanan)
    if request.method == 'POST':
        pesanan.delete()
        messages.success(request, f'Pesanan #{id_pesanan} berhasil dihapus.')
        return redirect('accounts:daftar_pesanan')
    return render(request, 'accounts/hapus_pesanan.html', {'pesanan': pesanan})

