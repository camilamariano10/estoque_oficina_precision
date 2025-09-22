# controle_estoque/views.py
from django.shortcuts import render, redirect, get_object_or_404
from .models import Item
from .forms import ItemForm, MovimentacaoForm # Os forms serão criados no próximo passo

def dashboard(request):
    itens = Item.objects.all().order_by('nome')
    return render(request, 'controle_estoque/dashboard.html', {'itens': itens})

def cadastrar_item(request):
    if request.method == 'POST':
        form = ItemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = ItemForm()
    return render(request, 'controle_estoque/cadastrar_item.html', {'form': form})

def movimentar_estoque(request, item_id):
    item = get_object_or_404(Item, pk=item_id)
    if request.method == 'POST':
        form = MovimentacaoForm(request.POST)
        if form.is_valid():
            tipo = form.cleaned_data['tipo']
            quantidade = form.cleaned_data['quantidade']
            if tipo == 'entrada':
                item.quantidade_atual += quantidade
            elif tipo == 'saida':
                item.quantidade_atual -= quantidade
            item.save()
            return redirect('dashboard')
    else:
        form = MovimentacaoForm()
    return render(request, 'controle_estoque/movimentar_estoque.html', {'form': form, 'item': item})