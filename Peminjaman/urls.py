from django.urls import path
from . import views

urlpatterns = [
    path('', views.peminjaman_list, name='peminjaman_list'),
    path('create/', views.peminjaman_create, name='peminjaman_create'),
    path('kembalikan/<int:id>/', views.ubah_status, name='ubah_status'),
]