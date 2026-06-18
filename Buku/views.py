from django.shortcuts import render, redirect
from django.db import connection

def Buku_list(request):
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM buku ORDER BY id DESC")
        rows = cursor.fetchall()

    return render(request, 'buku/list.html', {
        'buku': rows
    })

def Buku_create(request):
    if request.method == "POST":
        judul = request.POST['judul']
        pengarang = request.POST['pengarang']
        kategori = request.POST['kategori']
        penerbit = request.POST['penerbit']
        tahun = request.POST['tahun']
        rak = request.POST['rak']
        stok = request.POST['stok']
        deskripsi = request.POST['deskripsi']

        with connection.cursor() as cursor:
            cursor.execute("""
                INSERT INTO buku 
                (judul, pengarang, kategori, penerbit, tahun_terbit, rak, stok, deskripsi)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
            """, [judul, pengarang, kategori, penerbit, tahun, rak, stok, deskripsi])

        return redirect('Buku_list')

    return render(request, 'buku/create.html')

def Buku_detail(request, id):
    return render(request, 'buku/detail.html')

def Buku_edit(request, id):
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM buku WHERE id=%s", [id])
        buku = cursor.fetchone()

    if request.method == "POST":
        judul = request.POST['judul']
        pengarang = request.POST['pengarang']
        kategori = request.POST['kategori']
        penerbit = request.POST['penerbit']
        tahun = request.POST['tahun']
        rak = request.POST['rak']
        stok = request.POST['stok']
        deskripsi = request.POST['deskripsi']

        with connection.cursor() as cursor:
            cursor.execute("""
                UPDATE buku SET
                judul=%s,
                pengarang=%s,
                kategori=%s,
                penerbit=%s,
                tahun_terbit=%s,
                rak=%s,
                stok=%s,
                deskripsi=%s
                WHERE id=%s
            """, [judul, pengarang, kategori, penerbit, tahun, rak, stok, deskripsi, id])

        return redirect('Buku_list')

    return render(request, 'buku/edit.html', {
        'b': buku
    })

def Buku_delete(request, id):
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM buku WHERE id=%s", [id])
        buku = cursor.fetchone()

    if request.method == "POST":
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM buku WHERE id=%s", [id])
        return redirect('Buku_list')

    return render(request, 'buku/delete.html', {
        'b': buku
    })