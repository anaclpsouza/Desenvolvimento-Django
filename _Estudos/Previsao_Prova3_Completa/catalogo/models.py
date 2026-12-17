from django.db import models


class Categoria(models.Model):
    nome = models.CharField(max_length=100, unique=True)
    descricao = models.TextField(null=True, blank=True)
    ativa = models.BooleanField(default=True)

    class Meta:
        db_table = 'oficinas_categoria'
        ordering = ['nome']
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorias'

    def __str__(self):
        return self.nome


class Oficina(models.Model):
    titulo = models.CharField(max_length=150)
    descricao = models.TextField(null=True, blank=True)
    data_inicio = models.DateField()
    data_fim = models.DateField(null=True, blank=True)
    local = models.TextField(null=True, blank=True)
    limite_vagas = models.PositiveIntegerField()
    publicada = models.BooleanField(default=True)
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT)
   
    class Meta:
        db_table = 'oficinas_oficina'
        ordering = ['-data_inicio', 'titulo']
        verbose_name = 'Oficina'
        verbose_name_plural = 'Oficinas'

    def __str__(self):
        return self.titulo
