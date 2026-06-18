from django.shortcuts import render, redirect
from django.db import connection

def siswa_list(request):
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM siswa ORDER BY id DESC")
        rows = cursor.fetchall()

    return render(request, 'siswa/list.html', {
        'siswa': rows
    })


def siswa_create(request):
    if request.method == "POST":
        nama = request.POST['nama']
        kelas = request.POST['kelas']
        nis = request.POST['nis']
        is_active = True if request.POST.get('is_active') == 'on' else False

        with connection.cursor() as cursor:
            cursor.execute("""
                INSERT INTO siswa (nama, kelas, nis, is_active)
                VALUES (%s,%s,%s,%s)
            """, [nama, kelas, nis, is_active])

        return redirect('siswa_list')

    return render(request, 'siswa/create.html')

def siswa_edit(request, id):
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM siswa WHERE id=%s", [id])
        siswa = cursor.fetchone()

    if request.method == "POST":
        nama = request.POST['nama']
        kelas = request.POST['kelas']
        nis = request.POST['nis']
        is_active = True if request.POST.get('is_active') == 'on' else False

        with connection.cursor() as cursor:
            cursor.execute("""
                UPDATE siswa
                SET nama=%s, kelas=%s, nis=%s, is_active=%s
                WHERE id=%s
            """, [nama, kelas, nis, is_active, id])

        return redirect('siswa_list')

    return render(request, 'siswa/edit.html', {'s': siswa})


def siswa_delete(request, id):
    if request.method == "POST":
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM siswa WHERE id=%s", [id])
    return redirect('siswa_list')