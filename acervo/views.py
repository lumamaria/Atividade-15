from django.shortcuts import render, get_object_or_404
from .models import Livro, Autor

# Create your views here.

def listagem_livro(request):
    livro = Livro.objects.all()
    return render(request, 'acervo/livros/listagem_livro.html', {'livro':livro})

def detalhes_livro(request, id):
    livro_esp = Livro.objects.get(id=id)
    return render(request, 'acervo/livros/detalhe_livro.html', {'livro_esp': livro_esp})

def listagem_autor(request):
    autores = Autor.objects.all()
    return render(request, 'acervo/autores/listagem_autor.html', {'autores': autores})

def detalhes_autor(request, id):
    autor_esp = Autor.objects.get( id=id)
    return render(request, 'acervo/autores/detalhe_autor.html', {'autor_esp': autor_esp})