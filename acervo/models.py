from django.db import models

# Create your models here.
class Autor(models.Model):
    nome = models.CharField(max_length=120)
    ano_nascimento = models.IntegerField()
    email = models.EmailField()

    def __str__(self):
        return self.nome


class Livro(models.Model):
    titulo = models.CharField(max_length=200)
    data_lancamento = models.DateField()
    editora = models.CharField(max_length=300)
    resumo = models.TextField()

    def __str__(self):
        return self.titulo
    