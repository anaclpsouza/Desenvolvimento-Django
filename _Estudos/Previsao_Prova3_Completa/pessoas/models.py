from django.db import models
from django.contrib.auth.models import User
from catalogo.models import Oficina

class Participante(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telefone = models.CharField(max_length=20, null=True, blank=True)
    ativo = models.BooleanField(default=True)

    class Meta:
        db_table = 'oficinas_participante'
        ordering = ['nome']
        verbose_name = 'Participante'
        verbose_name_plural = 'Participantes'

    def __str__(self):
        return self.nome


class PerfilParticipante(models.Model):
    participante = models.OneToOneField(Participante, on_delete=models.CASCADE, related_name='perfil')
    biografia = models.TextField(null=True, blank=True)
    data_nascimento = models.DateField()

    class Meta:
        db_table = 'oficinas_perfil_participante'
        ordering = ['participante']
        verbose_name = 'Perfil do Participante'
        verbose_name_plural = 'Perfis dos Participantes'

    def __str__(self):
        return f"Perfil de {self.participante.nome}"

class Instrutor(models.Model):
    oficina =  models.ManyToManyField(Oficina, blank=True)
    nome = models.TextField()
    email = models.EmailField(unique=True)
    mini_biografia = models.TextField( null=True, blank=True)
    ativo = models.BooleanField(default=True)

    class Meta:
        db_table = 'oficinas_instrutor'
        ordering = ['nome']
        verbose_name = 'Instrutor'
        verbose_name_plural = 'Instrutores'

    def __str__(self):
        return self.nome

