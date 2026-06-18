from datetime import date
from django.shortcuts import render, redirect
from django.db import connection


def peminjaman_list(request):
    today = date.today()

    with connection.cursor() as cursor:
        # Update otomatis jadi Terlambat
        cursor.execute("""
            UPDATE peminjaman
            SET status='Terlambat'
            WHERE status='Dipinjam'
            AND jatuh_tempo < %s
        """, [today])

        # Ambil data JOIN
        cursor.execute("""
            SELECT p.id, s.nama, b.judul, 
                   p.tanggal_pinjam, p.jatuh_tempo, p.status
            FROM peminjaman p
            JOIN siswa s ON p.siswa_id = s.id
            JOIN buku b ON p.buku_id = b.id
            ORDER BY p.id DESC
        """)
        rows = cursor.fetchall()

    return render(request, 'peminjaman/list.html', {
        'data': rows
    })
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT p.id, s.nama, b.judul, 
                   p.tanggal_pinjam, p.jatuh_tempo, p.status
            FROM peminjaman p
            JOIN siswa s ON p.siswa_id = s.id
            JOIN buku b ON p.buku_id = b.id
            ORDER BY p.id DESC
        """)
        rows = cursor.fetchall()

    return render(request, 'peminjaman/list.html', {
        'data': rows
    })


def peminjaman_create(request):
    with connection.cursor() as cursor:
        cursor.execute("SELECT id, nama FROM siswa")
        siswa = cursor.fetchall()

        cursor.execute("SELECT id, judul FROM buku WHERE stok > 0")
        buku = cursor.fetchall()

    if request.method == "POST":
        siswa_id = request.POST['siswa']
        buku_id = request.POST['buku']
        tanggal_pinjam = request.POST['tanggal_pinjam']
        jatuh_tempo = request.POST['jatuh_tempo']
        keperluan = request.POST['keperluan']
        status = "Dipinjam"

        with connection.cursor() as cursor:
            cursor.execute("""
                INSERT INTO peminjaman
                (siswa_id, buku_id, tanggal_pinjam, jatuh_tempo, keperluan, status)
                VALUES (%s,%s,%s,%s,%s,%s)
            """, [siswa_id, buku_id, tanggal_pinjam, jatuh_tempo, keperluan, status])

            # Kurangi stok buku
            cursor.execute("""
                UPDATE buku SET stok = stok - 1 WHERE id=%s
            """, [buku_id])

        return redirect('peminjaman_list')

    return render(request, 'peminjaman/create.html', {
        'siswa': siswa,
        'buku': buku
    })


def ubah_status(request, id):
    with connection.cursor() as cursor:
        cursor.execute("""
            UPDATE peminjaman
            SET status='Dikembalikan'
            WHERE id=%s
        """, [id])

        # Tambah stok kembali
        cursor.execute("""
            UPDATE buku SET stok = stok + 1
            WHERE id = (
                SELECT buku_id FROM peminjaman WHERE id=%s
            )
        """, [id])

    return redirect('peminjaman_list')