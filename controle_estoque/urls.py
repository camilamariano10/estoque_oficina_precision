# controle_estoque/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('cadastrar/', views.cadastrar_item, name='cadastrar_item'),
    path('movimentar/<int:item_id>/', views.movimentar_estoque, name='movimentar_estoque'),
]