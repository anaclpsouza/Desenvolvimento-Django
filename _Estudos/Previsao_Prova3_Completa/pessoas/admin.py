from django.contrib import admin
from .models import Participante, PerfilParticipante, Instrutor


@admin.register(Participante)
class ParticipanteAdmin(admin.ModelAdmin):
    list_display = ['id', 'nome', 'email', 'usuario__first_name', 'usuario__last_name', 'ativo']
    list_display_links = ['nome']
    list_filter = ['ativo']
    list_editable = ['ativo']
    search_fields = ['nome', 'email']
    search_help_text = 'Digite o nome ou e-mail do participante para pesquisar.'


@admin.register(PerfilParticipante)
class PerfilParticipanteAdmin(admin.ModelAdmin):
    list_display = ['participante', 'data_nascimento']
    list_display_links = ['participante']


@admin.register(Instrutor)
class InstrutorAdmin(admin.ModelAdmin):
    list_display = ['nome', 'email', 'ativo']
    list_display_links = ['nome']
    list_filter = ['ativo']
    list_editable = ['ativo']
    search_fields = ['nome']
    search_help_text = 'Digite o nome do instrutor para pesquisar.'
    raw_id_fields = ['oficina']
