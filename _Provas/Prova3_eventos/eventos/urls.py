from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView

from . import views

app_name = 'eventos'

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', LoginView.as_view(template_name='eventos/login.html'), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('eventos/abertos/', views.lista_eventos, name='eventos_abertos'),
    path('eventos/inscrever/', views.inscricao, name='inscrever'),
]
