# core/urls.py
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views  # IMPORTA AS VIEWS PRONTAS DE LOGIN DO DJANGO

urlpatterns = [
    path('admin/', admin.site.urls),

    # Rotas de Login e Logout gerenciadas automaticamente pelo Django
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    path('', include('main.urls')),
]