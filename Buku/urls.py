from django.urls import path
from . import views

urlpatterns = [
   path('', views.Buku_list, name='Buku_list'),
    path('create/', views.Buku_create, name='buku_create'),
    path('detail/<int:id>/', views.Buku_detail, name='buku_detail'),
    path('edit/<int:id>/', views.Buku_edit, name='buku_edit'),
    path('delete/<int:id>/', views.Buku_delete, name='buku_delete'),
   
]