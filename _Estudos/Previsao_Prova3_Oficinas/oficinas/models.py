from django.db import models
from django.contrib.auth.models import User


class Instrutor(models.Model):
    nome = models.CharField(max_length=200)
    biografia = models.TextField(blank=True, null=True)

    class Meta:
        verbose_name = 'Instrutor'
        verbose_name_plural = 'Instrutores'

    def __str__(self):
        return self.nome


class Oficina(models.Model):
    titulo = models.CharField(max_length=200)
    ano_edicao = models.PositiveIntegerField()
    instrutores = models.ManyToManyField(Instrutor)
    disponivel = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Oficina'
        verbose_name_plural = 'Oficinas'

    def __str__(self):
        return self.titulo


class Participante(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    curso = models.CharField(max_length=255, blank=True, null=True)
    telefone = models.CharField(max_length=20, blank=True, null=True)

    class Meta:
        verbose_name = 'Participante'
        verbose_name_plural = 'Participantes'

    def __str__(self):
        return self.usuario.username


class Inscricao(models.Model):
    oficina = models.ForeignKey(Oficina, on_delete=models.CASCADE)
    participante = models.ForeignKey(Participante, on_delete=models.CASCADE)
    data_inscricao = models.DateField(auto_now_add=True)
    data_conclusao = models.DateField(blank=True, null=True)

    class Meta:
        verbose_name = 'Inscrição'
        verbose_name_plural = 'Inscrições'

    def __str__(self):
        return f'{self.oficina.titulo} - {self.participante.usuario.username}'
