from django.db import models


class Post(models.Model):
    titulo = models.CharField(max_length=200)
    conteudo = models.TextField(help_text="Aceita código HTML")
    data_postagem = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-data_postagem']

    def __str__(self):
        return self.titulo
