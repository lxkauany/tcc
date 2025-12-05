from django.urls import path
from . import views

urlpatterns = [
    # listar refeições
    path('', views.listar_refeicoes, name='listar_refeicoes'),

    # detalhe da refeição
    path('<int:refeicao_id>/', views.detalhe_refeicao, name='detalhe_refeicao'),

    # adicionar refeição
    path('adicionar/', views.adicionar_refeicao, name='adicionar_refeicao'),

    # alterar refeição
    path('<int:refeicao_id>/alterar/', views.alterar_refeicao, name='alterar_refeicao'),

    # excluir refeição
    path('<int:refeicao_id>/excluir/', views.excluir_refeicao, name='excluir_refeicao'),
]
