from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Admin',
            fields=[
                ('id_admin', models.AutoField(primary_key=True, serialize=False)),
                ('nama', models.CharField(max_length=100)),
                ('email', models.EmailField(max_length=100, unique=True)),
                ('password', models.CharField(max_length=128)),
            ],
            options={
                'verbose_name': 'Admin',
                'verbose_name_plural': 'Admin',
                'db_table': 'admin',
            },
        ),
        migrations.CreateModel(
            name='Meja',
            fields=[
                ('id_meja', models.AutoField(primary_key=True, serialize=False)),
                ('nomor_meja', models.CharField(max_length=10, unique=True)),
                ('kapasitas', models.PositiveIntegerField(default=2)),
            ],
            options={
                'verbose_name': 'Meja',
                'verbose_name_plural': 'Meja',
                'db_table': 'meja',
            },
        ),
        migrations.CreateModel(
            name='Pelanggan',
            fields=[
                ('id_pelanggan', models.AutoField(primary_key=True, serialize=False)),
                ('nama', models.CharField(max_length=100)),
                ('email', models.EmailField(max_length=100, unique=True)),
                ('telepon', models.CharField(max_length=20)),
                ('password', models.CharField(max_length=128)),
            ],
            options={
                'verbose_name': 'Pelanggan',
                'verbose_name_plural': 'Pelanggan',
                'db_table': 'pelanggan',
            },
        ),
        migrations.CreateModel(
            name='Pesanan',
            fields=[
                ('id_pesanan', models.AutoField(primary_key=True, serialize=False)),
                ('tanggal_pesan', models.DateTimeField(auto_now_add=True)),
                ('status_pesanan', models.CharField(choices=[('menunggu', 'Menunggu'), ('diproses', 'Diproses'), ('selesai', 'Selesai'), ('dibatalkan', 'Dibatalkan')], default='menunggu', max_length=20)),
                ('total', models.IntegerField(default=0)),
                ('id_admin', models.ForeignKey(db_column='id_admin', null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='pesanan_set', to='accounts.admin')),
                ('id_meja', models.ForeignKey(db_column='id_meja', null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='pesanan_set', to='accounts.meja')),
                ('id_pelanggan', models.ForeignKey(db_column='id_pelanggan', on_delete=django.db.models.deletion.CASCADE, related_name='pesanan_set', to='accounts.pelanggan')),
            ],
            options={
                'verbose_name': 'Pesanan',
                'verbose_name_plural': 'Pesanan',
                'db_table': 'pesanan',
                'ordering': ['-tanggal_pesan'],
            },
        ),
    ]
