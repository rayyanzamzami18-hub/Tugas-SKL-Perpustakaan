from django.shortcuts import render
from django.db import connection

def dashboard(request):
    with connection.cursor() as cursor:
        cursor.execute("SELECT COUNT(*) FROM buku")
        total_buku = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM siswa")
        total_siswa = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM peminjaman WHERE status='Dipinjam'")
        dipinjam = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM peminjaman WHERE status='Dikembalikan'")
        dikembalikan = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM peminjaman WHERE status='Terlambat'")
        terlambat = cursor.fetchone()[0]

    return render(request, 'dashboard.html', {
        'total_buku': total_buku,
        'total_siswa': total_siswa,
        'dipinjam': dipinjam,
        'dikembalikan': dikembalikan,
        'terlambat': terlambat,
    })