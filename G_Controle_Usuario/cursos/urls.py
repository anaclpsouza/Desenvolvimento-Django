from django.urls import path
from . import views

app_name = 'cursos'

urlpatterns = [
    path('', views.index, name='principal'),
    path('cria/instrutor/', views.cria_instrutor, name='cria_instrutor'),
    path('lista/instrutor/', views.lista_instrutor, name='lista_instrutor'),
    path('lista/instrutor-60/', views.lista_instrutor_60, name='lista_instrutor_60'),
    path('atualiza/instrutor/<int:instrutor_id>/', views.atualiza_instrutor, name='atualiza_instrutor'),
    path('exclui/instrutor/<int:instrutor_id>/', views.exclui_instrutor, name='exclui_instrutor'),
    path('consulta/instrutor/<int:instrutor_id>/', views.consulta_instrutor, name='consulta_instrutor'),
    path('cria/area/', views.cria_area, name='cria_area'),
    path('lista/area/', views.lista_area, name='lista_area'),
    path('consulta/area/<int:area_id>/', views.consulta_area, name='consulta_area'),
    path('exclui/area/<int:area_id>/', views.exclui_area, name='exclui_area'),
    path('atualiza/area/<int:area_id>/', views.atualiza_area, name='atualiza_area'),
    path('pesquisa/area/', views.pesquisa_area, name='pesquisa_area'),
]
