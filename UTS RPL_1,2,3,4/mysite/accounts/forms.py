from django import forms
from django.core.validators import validate_email
from .models import Pesanan, Pelanggan, Meja, Admin
import re

class PesananForm(forms.ModelForm):
    class Meta:
        model = Pesanan
        fields = ['id_pelanggan', 'id_meja', 'id_admin', 'status_pesanan', 'total']
        # ... (labels dan widgets tetap sama)

    def clean_total(self):
        total = self.cleaned_data.get('total')
        try:
            # Konversi ke float/int karena total biasanya melibatkan angka
            total_val = float(total)
            if total_val < 0:
                raise forms.ValidationError("Total tidak boleh negatif.")
            return total_val
        except (ValueError, TypeError):
            raise forms.ValidationError("Total harus berupa angka.")

class PelangganForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    
    class Meta:
        model = Pelanggan 
        fields = ['nama', 'email', 'telepon', 'password']
        
    def clean_telepon(self):
        telepon = self.cleaned_data.get('telepon')
        if not telepon.isdigit():
            raise forms.ValidationError("Nomor telepon hanya boleh berisi angka.")
        if len(telepon) < 10 or len(telepon) > 13:
            raise forms.ValidationError("Nomor telepon harus antara 10-13 digit.")
        return telepon

    # TAMBAHKAN FUNGSI INI DI BAWAHNYA
    def clean_nama(self):
        nama = self.cleaned_data.get('nama')
        if not re.fullmatch(r'[A-Za-z\s]+', nama):
            raise forms.ValidationError("Nama hanya boleh berisi huruf.")
        return nama
    
class MejaForm(forms.ModelForm):
    class Meta:
        model = Meja
        fields = ['nomor_meja', 'kapasitas']

    def clean_nomor_meja(self):
        nomor = self.cleaned_data.get('nomor_meja')
        try:
            val = int(nomor)
            if val <= 1:
                raise forms.ValidationError("Nomor meja harus lebih besar dari 0.")
            return val
        except (ValueError, TypeError):
            raise forms.ValidationError("Nomor meja harus berupa angka.")

    def clean_kapasitas(self):
        kapasitas = self.cleaned_data.get('kapasitas')
        try:
            val = int(kapasitas)
            if val < 1:
                raise forms.ValidationError("Kapasitas minimal adalah 1 orang.")
            return val
        except (ValueError, TypeError):
            raise forms.ValidationError("Kapasitas harus berupa angka.")

class AdminForm(forms.ModelForm):
    password = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(render_value=True),
        required=True,
    )

    class Meta:
        # INI BAGIAN YANG PENTING
        model = Admin 
        fields = ['nama', 'email', 'password']
        labels = {
            'nama': 'Nama',
            'email': 'Email',
        }

    def clean_nama(self):
        nama = self.cleaned_data.get('nama')
        if not re.fullmatch(r'[A-Za-z\s]+', nama):
            raise forms.ValidationError("Nama hanya boleh berisi huruf.")
        return nama

    def clean_email(self):
        email = self.cleaned_data.get('email')
        try:
            validate_email(email)
        except forms.ValidationError:
            raise forms.ValidationError("Format email tidak valid.")
        return email