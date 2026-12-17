from django.contrib import admin
from .models import Categoria, Oficina


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['nome', 'descricao', 'ativa']
    list_display_links = ['nome']
    list_filter = ['ativa']
    list_editable = ['ativa']
    search_fields = ['nome']
    search_help_text = 'Digite o nome da categoria para pesquisar.'


@admin.register(Oficina)
class OficinaAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'categoria', 'data_inicio', 'limite_vagas', 'publicada']
    list_display_links = ['titulo']
    list_filter = ['publicada', 'categoria']
    list_editable = ['publicada']
    search_fields = ['titulo']
    search_help_text = 'Digite o título da oficina para pesquisar.'
    ordering = ['-data_inicio', 'titulo']
