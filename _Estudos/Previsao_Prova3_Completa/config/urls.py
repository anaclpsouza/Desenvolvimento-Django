from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('sistema.urls')),
    path('inscricoes/', include('inscricoes.urls')),
    path('pessoas/', include('pessoas.urls')),
    path('', include('catalogo.urls')),
]
