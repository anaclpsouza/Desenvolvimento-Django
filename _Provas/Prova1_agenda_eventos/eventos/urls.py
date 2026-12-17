from django.urls import path
from . import views

app_name = 'eventos'

urlpatterns = [
    path('', views.lista, name='lista'),
    path('detalhe/<int:id>/', views.detalhe, name='detalhe'),
    path('json/<int:id>/', views.detalhe_json, name='json'),
    path('download/<int:id>/', views.download, name='download'),
]
