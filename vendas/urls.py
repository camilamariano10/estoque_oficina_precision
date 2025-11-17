from django.urls import path
from .views import NovaVendaView

urlpatterns = [
    path('vendas/nova/', NovaVendaView.as_view(), name='nova_venda'),
]
