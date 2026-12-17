from django.db import models
from django.contrib.auth.models import User


class CategoriaEvento(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True, null=True)

    class Meta:
        verbose_name = 'Categoria de evento'
        verbose_name_plural = 'Categorias de eventos'

    def __str__(self):
        return self.nome


class Evento(models.Model):
    titulo = models.CharField(max_length=200)
    descricao = models.TextField(blank=True, null=True)
    data_evento = models.DateField()
    local = models.CharField(max_length=200)
    categoria = models.ForeignKey(CategoriaEvento, on_delete=models.CASCADE)
    inscricoes_abertas = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Evento'
        verbose_name_plural = 'Eventos'

    def __str__(self):
        return self.titulo


class Participante(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    curso = models.CharField(max_length=120, blank=True, null=True)
    telefone = models.CharField(max_length=20, blank=True, null=True)

    class Meta:
        verbose_name = 'Participante'
        verbose_name_plural = 'Participantes'

    def __str__(self):
        return self.usuario.username


class Inscricao(models.Model):
    evento = models.ForeignKey(Evento, on_delete=models.CASCADE)
    participante = models.ForeignKey(Participante, on_delete=models.CASCADE)
    data_inscricao = models.DateField(auto_now_add=True)
    confirmada = models.BooleanField(default=False)

    class Meta:
        verbose_name = 'Inscrição'
        verbose_name_plural = 'Inscrições'

    def __str__(self):
        return f'{self.evento.titulo} - {self.participante.usuario.username}'
