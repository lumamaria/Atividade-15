from django.urls import path
from . import views

urlpatterns = [
    path('', views.listagem_livro, name='inicio'),

    path('listagem_livro/', views.listagem_livro, name='listagem_livro'),
    path('livros/<int:id>/', views.detalhes_livro, name='detalhes_livro'),

    path('listagem_autor/', views.listagem_autor, name='listagem_autor'),
    path('autores/<int:id>/', views.detalhes_autor, name='detalhes_autor'),
]