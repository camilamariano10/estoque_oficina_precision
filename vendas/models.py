from django.db import models, transaction
from django.core.exceptions import ValidationError
from controle_estoque.models import Item  # ajuste o nome do app se for diferente

class Cliente(models.Model):
    nome = models.CharField(max_length=120)
    email = models.EmailField(blank=True, null=True)

    def __str__(self):
        return self.nome


class Venda(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT)
    produto = models.ForeignKey(Item, on_delete=models.PROTECT)
    quantidade = models.PositiveIntegerField()
    data = models.DateTimeField(auto_now_add=True)

    def clean(self):
        if self.quantidade <= 0:
            raise ValidationError("A quantidade deve ser maior que zero.")

        if self.produto.estoque_precision < self.quantidade:
            raise ValidationError(f"Estóque insuficiente. Estoque atual: {self.produto.estoque_precision}")

    @transaction.atomic
    def save(self, *args, **kwargs):
        # Valida antes de salvar
        self.clean()

        # Baixa de estoque
        produto = self.produto
        produto.estoque_precision -= self.quantidade
        produto.save()

        super(Venda, self).save(*args, **kwargs)

    def __str__(self):
        return f"{self.cliente} - {self.produto} ({self.quantidade})"
