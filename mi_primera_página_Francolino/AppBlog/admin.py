from django.contrib import admin
from .models import Autor, Categoria, Post

@admin.register(Autor)
class AutorAdmin(admin.modelAdmin):
    list_display = ('nombre', 'apellido', 'email')

admin.site.register(Categoria)
admin.site.register(Post)
