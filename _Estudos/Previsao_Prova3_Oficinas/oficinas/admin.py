from django.contrib import admin
from .models import Instrutor, Oficina, Participante, Inscricao


@admin.register(Instrutor)
class InstrutorAdmin(admin.ModelAdmin):
    list_display = ['nome', 'biografia']
    list_display_links = ['nome']
    search_fields = ['nome']
    search_help_text = 'Digite o nome do instrutor para pesquisar.'


@admin.register(Oficina)
class OficinaAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'ano_edicao', 'disponivel']
    list_display_links = ['titulo']
    list_filter = ['disponivel']
    list_editable = ['disponivel']


@admin.register(Participante)
class ParticipanteAdmin(admin.ModelAdmin):
    list_display = ['id', 'primeiro_nome', 'ultimo_nome']
    list_display_links = ['primeiro_nome']

    @admin.display(description='Primeiro nome', ordering='usuario__first_name')
    def primeiro_nome(self, obj):
        return obj.usuario.first_name

    @admin.display(description='Último nome', ordering='usuario__last_name')
    def ultimo_nome(self, obj):
        return obj.usuario.last_name


@admin.register(Inscricao)
class InscricaoAdmin(admin.ModelAdmin):
    list_display = ['oficina', 'primeiro_nome_participante', 'data_inscricao']
    list_display_links = ['oficina']
    list_filter = ['participante__usuario__first_name']
    search_fields = ['oficina__titulo']
    readonly_fields = ['data_inscricao', 'data_conclusao']
    ordering = ['-data_inscricao']

    @admin.display(description='Participante', ordering='participante__usuario__first_name')
    def primeiro_nome_participante(self, obj):
        return obj.participante.usuario.first_name
