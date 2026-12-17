from django.contrib import admin
from .models import Autor, Livro, Leitor, Emprestimo


@admin.register(Autor)
class AutorAdmin(admin.ModelAdmin):
    list_display = ['nome', 'biografia']
    list_display_links = ['nome']
    search_fields = ['nome']
    search_help_text = 'Digite o nome do autor para pesquisar.'


@admin.register(Livro)
class LivroAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'ano_publicacao', 'disponivel']
    list_display_links = ['titulo']
    list_filter = ['disponivel']
    list_editable = ['disponivel']


@admin.register(Leitor)
class LeitorAdmin(admin.ModelAdmin):
    list_display = ['id', 'usuario__first_name', 'usuario__last_name']
    list_display_links = ['usuario__first_name']


@admin.register(Emprestimo)
class EmprestimoAdmin(admin.ModelAdmin):
    list_display = ['livro', 'leitor__usuario__first_name', 'data_emprestimo']
    list_display_links = ['livro']
    list_filter = ['leitor__usuario__first_name']
    search_fields = ['livro__titulo']
    readonly_fields = ['data_emprestimo', 'data_devolucao']
    ordering = ['-data_emprestimo']
