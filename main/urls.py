# main/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.painel_principal, name='painel_home'),
    path('cadastro/', views.cadastrar_servidor, name='cadastrar_servidor'),
    path('editar/<int:pk>/', views.editar_servidor, name='editar_servidor'),
]