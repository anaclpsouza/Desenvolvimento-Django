from django.contrib import admin
from .models import Operacao


@admin.register(Operacao)
class OperacaoAdmin(admin.ModelAdmin):
    list_display = ['id', 'num1', 'operacao', 'num2', 'resultado', 'usuario']
    list_filter = ['operacao', 'usuario']
    search_fields = ['operacao', 'usuario__username']
