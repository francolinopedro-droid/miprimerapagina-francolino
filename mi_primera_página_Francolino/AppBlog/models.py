from django.db import models

class Autor(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    bio = models.TextField(blank=true, null=True)


    def __str__(self):
        return f'{self.nombre} {self.apellido}'
    
class Categoría(models.Model):
    nombre = models.CharField(max_length=50)

    def __str__(self):
        return f'self.nombre'
    

    class Post(models.Model):
            titulo = models.CharField(max_length=200)
            contenido = models.TextField()
            fecha_publicacion = models.DateTimeField(auto_now_add=True)
            autor = models.ForeignKey(Autor, on_delete=models.CASCADE, related_name='posts')
            Categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True, blank=True, related_name='posts')
            publicado = models.BooleanField(default=False)

    def __str__(self):
        return f'self.titulo'