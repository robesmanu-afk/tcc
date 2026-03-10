from django.db import models

# Create your models here.
class Ator(models.Model):
    pass

class Categoria(models.Model):
    pass

class Movie(models.Model):
    nome = models.CharField(max_length=32)
    descricao = models.TextField()
