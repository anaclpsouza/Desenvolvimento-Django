from django.contrib import admin
from .models import Evento, CategoriaEvento, Participante, Inscricao

# Registre e configure os modelos conforme os requisitos da avaliação.

@admin.register(CategoriaEvento)
class CategoriaEvento(admin.ModelAdmin):
    list_display = ['nome', 'descricao']
    list_display_links = ['nome']
    search_fields = ['nome']
    search_help_text = 'Digite o nome da categoria para pesquisar.'
    
@admin.register(Evento)
class Evento(admin.ModelAdmin):
    list_display = ['titulo', 'data_evento', 'categoria__nome', 'inscricoes_abertas']
    list_display_links = ['titulo']
    list_filter = ['inscricoes_abertas']
    list_editable = ['inscricoes_abertas']
    
@admin.register(Participante)
class Participante(admin.ModelAdmin):
    list_display = ['id', 'usuario__first_name', 'usuario__last_name']
    list_display_links = ['usuario__first_name']
    
@admin.register(Inscricao)
class Inscricao(admin.ModelAdmin):
    list_display = ['evento', 'participante__usuario__first_name', 'data_inscricao']
    ordering = ['-data_inscricao']
    list_display_links = ['evento']
    list_filter = ['participante__usuario__first_name']
    search_fields = ['evento__titulo']
    readonly_fields = ['data_inscricao']