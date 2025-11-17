from django.shortcuts import render, redirect
from django.contrib import messages
from django.views import View
from .forms import VendaForm

class NovaVendaView(View):
    template_name = 'vendas/venda_form.html'

    def get(self, request):
        form = VendaForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = VendaForm(request.POST)
        if form.is_valid():
            try:
                form.save()
                messages.success(request, "Venda registrada com sucesso!")
                return redirect('nova_venda')
            except Exception as e:
                messages.error(request, f"Erro ao registrar venda: {e}")
        return render(request, self.template_name, {'form': form})
