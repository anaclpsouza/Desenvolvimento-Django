from django.contrib import admin
from .models import Inscricao


@admin.register(Inscricao)
class InscricaoAdmin(admin.ModelAdmin):
    list_display = ['oficina', 'participante', 'data_inscricao', 'ativa']
    list_display_links = ['oficina']
    list_filter = ['ativa', 'participante__nome']
    list_editable = ['ativa']
    search_fields = ['oficina__titulo', 'participante__nome']
    search_help_text = 'Pesquise pelo título da oficina ou nome do participante.'
    readonly_fields = ['data_inscricao']
    ordering = ['-data_inscricao']
