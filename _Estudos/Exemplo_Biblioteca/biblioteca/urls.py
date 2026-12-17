from django.urls import path
from . import views
from django.contrib.auth.views import LoginView, LogoutView

app_name = 'biblioteca'

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', LoginView.as_view(template_name='biblioteca/login.html'), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('livros_disponiveis/', views.livros_disponiveis, name='livros_disponiveis'),
    path('registrar_emprestimo/', views.registrar_emprestimo, name='registrar_emprestimo'),
]