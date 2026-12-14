from django.contrib.auth.models import User
from django.db import models


class Operacao(models.Model):
    OPERACAO_CHOICES = [
        ('soma', 'Soma'),
        ('subtracao', 'Subtração'),
        ('multiplicacao', 'Multiplicação'),
        ('divisao', 'Divisão'),
    ]

    num1 = models.IntegerField(verbose_name='Número 1')
    num2 = models.IntegerField(verbose_name='Número 2')
    operacao = models.CharField(max_length=20, choices=OPERACAO_CHOICES, verbose_name='Operação')
    resultado = models.FloatField(verbose_name='Resultado')
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Usuário')

    class Meta:
        db_table = 'calculos_operacao'
        ordering = ['-id']
        verbose_name = 'Operação'
        verbose_name_plural = 'Operações'

    def __str__(self):
        return f'{self.num1} ({self.get_operacao_display()}) {self.num2} = {self.resultado}'
