# controle_estoque/forms.py
from django import forms
from .models import Item

class ItemForm(forms.ModelForm):
    class Meta:
        model = Item
        fields = ['nome', 'codigo_referencia', 'localizacao', 'quantidade_atual', 'estoque_minimo']

class MovimentacaoForm(forms.Form):
    TIPO_CHOICES = [
        ('entrada', 'Entrada'),
        ('saida', 'Saída'),
    ]
    tipo = forms.ChoiceField(choices=TIPO_CHOICES)
    quantidade = forms.IntegerField(min_value=1)