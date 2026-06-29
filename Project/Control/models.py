from django.db import models

class Cancha(models.Model):
    Id = models.AutoField(primary_key=True)
    Imagen = models.ImageField(upload_to='canchas/', blank=True, null=True)
    Nombre = models.CharField(max_length=100)
    Direccion = models.CharField(max_length=150)
    Descripcion = models.TextField(blank=True, null=True)
    Precio_hora = models.IntegerField()
    Activa = models.BooleanField(default=True)
    def __str__(self):
        return self.Nombre
