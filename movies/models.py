from django.db import models

class Filme(models.Model):
    titulo = models.CharField(max_length=255)
    data_lancamento = models.CharField(max_length=50, null=True, blank=True)
    duracao = models.IntegerField(null=True, blank=True)
    classificacao = models.CharField(max_length=10, null=True, blank=True)
    nota = models.FloatField(null=True, blank=True)
    popularidade = models.IntegerField(default=0)
    contagem_votos = models.IntegerField(default=0)
    descricao = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.titulo
