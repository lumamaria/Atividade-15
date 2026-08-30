from django.contrib import admin
from .models import Autor, Livro

# Register your models here.

class AutorAdmin(admin.ModelAdmin):
    list_display = ('nome', 'email', 'ano_nascimento')
    search_fields = ('nome', 'email')


class LivroAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'data_lancamento', 'editora')
    search_fields = ('titulo', 'editora')
    list_filter = ('data_lancamento','editora')


admin.site.register(Autor, AutorAdmin)
admin.site.register(Livro, LivroAdmin)