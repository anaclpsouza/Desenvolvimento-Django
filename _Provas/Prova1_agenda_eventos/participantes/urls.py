from django.urls import path
from . import views

app_name = 'participantes'

urlpatterns = [
    path('perfil/<int:id>/', views.perfil, name='perfil'),
]
