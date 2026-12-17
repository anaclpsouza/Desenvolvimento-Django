from django.urls import path
from . import views

app_name = 'pessoas'

urlpatterns = [
    path('', views.pessoas, name='pessoas'),
    path('participante/cria/', views.participante_cria, name='participante_cria'),
    path('instrutor/cria/', views.instrutor_cria, name='instrutor_cria'),
]
