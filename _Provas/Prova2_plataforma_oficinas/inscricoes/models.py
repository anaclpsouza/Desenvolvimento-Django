from django.db import models
from pessoas.models import Participante
from catalogo.models import Oficina


class Inscricao(models.Model):
    data_inscricao = models.DateField(auto_now_add=True)
    ativa = models.BooleanField(default=True)
    participante = models.ForeignKey(Participante, on_delete=models.CASCADE)
    oficina = models.ForeignKey(Oficina, on_delete=models.CASCADE)

    class Meta:
        db_table = 'oficinas_inscricao'
        ordering = ['-data_inscricao']
        verbose_name = 'Inscricao'
        verbose_name_plural = 'Inscricoes'

    def __str__(self):
        return f'{self.participante.nome} - {self.oficina.titulo}'


