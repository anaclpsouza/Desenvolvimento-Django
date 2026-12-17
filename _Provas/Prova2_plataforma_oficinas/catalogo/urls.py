from django.urls import path
from . import views

app_name = 'catalogo'

urlpatterns = [
    path('', views.principal, name='principal'),
    path('categorias/', views.lista_categorias, name='categorias'),
    path('categoria/cria/', views.categoria_cria, name='categoria_cria'),
    path('oficina/cria/', views.oficina_cria, name='oficina_cria'),
    path('oficina/<int:id_oficina>/', views.consulta_oficina, name='consulta_oficina'),
    path('lista-oficinas/', views.lista_oficinas, name='oficinas'),
    path('lista-oficinas/filtro/', views.lista_oficinas_filtro, name='oficinas_filtro'),
    path('lista-oficinas/pesquisa/', views.lista_oficinas_pesquisa, name='oficinas_pesquisa'),
]
