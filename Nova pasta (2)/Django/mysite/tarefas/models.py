from django.db import models

# Create your models here.
class Tarefa(models.Model):
   # String titulo;
   # titulo varchar(100);
   titulo = models.TextField(max_length=100)
   descricao = models.TextField(max_length=500)
   status = models.CharField(max_length=10)
   data_conclusao = models.DateField()
   frequencia = models.IntegerField()

