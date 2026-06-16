from django.db import models

# Create your models here.
class Rol(models.Model):
    Nombre=models.CharField(max_length=30)
    def __str__(self):
        return self.Nombre

class Usuario(models.Model):
    Id = models.AutoField(primary_key=True)
    Nombre=models.CharField(max_length=100)
    Email=models.CharField( max_length=255)
    Clave=models.CharField(max_length=255)
    Activo = models.BooleanField(default=True)
    RolUsuario = models.ForeignKey(
        Rol,
        on_delete=models.CASCADE,
        default=2
    )
    def __str__(self):
        return self.Nombre
