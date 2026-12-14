from django.urls import path
from . import views

app_name = 'calculos'

urlpatterns = [
    path('', views.index, name='principal'),
    path('operacao/', views.realizar_operacao, name='realizar_operacao'),
    path('resultado/<int:operacao_id>/', views.resultado, name='resultado'),
    path('operacoes/', views.lista_operacoes, name='lista_operacoes'),
    path('operacoes/exclusao/', views.lista_exclusao, name='lista_exclusao'),
    path('operacoes/excluir/<int:operacao_id>/', views.excluir_operacao, name='excluir_operacao'),
]
