# controle_estoque/models.py
from django.db import models

class Item(models.Model):
    nome = models.CharField(max_length=100)
    codigo_referencia = models.CharField(max_length=50, unique=True)
    localizacao = models.CharField(max_length=50)
    quantidade_atual = models.IntegerField(default=0)
    estoque_minimo = models.IntegerField(default=0)
    
    def __str__(self):
        return self.nome