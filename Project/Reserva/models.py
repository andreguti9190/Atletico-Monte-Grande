from django.db import models
from Control.models import Cancha
from datetime import date

# Create your models here.s

class Cliente(models.Model):
    Id = models.AutoField(primary_key=True)
    Nombre = models.CharField(max_length=100)
    Telefono = models.CharField(max_length=20)
    def __str__(self):
        return self.Nombre

class Reserva(models.Model):
    HORARIOS = [
        ('09:00', '09:00 - 10:00'),
        ('10:00', '10:00 - 11:00'),
        ('11:00', '11:00 - 12:00'),
        ('12:00', '12:00 - 13:00'),
        ('13:00', '13:00 - 14:00'),
        ('14:00', '14:00 - 15:00'),
        ('15:00', '15:00 - 16:00'),
        ('16:00', '16:00 - 17:00'),
        ('17:00', '17:00 - 18:00'),
        ('18:00', '18:00 - 19:00'),
        ('19:00', '19:00 - 20:00'),
        ('20:00', '20:00 - 21:00'),
        ('21:00', '21:00 - 22:00'),
        ('22:00', '22:00 - 23:00'),
        ('23:00', '23:00 - 24:00'),
    ]
    Id= models.AutoField(primary_key=True)
    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.CASCADE
    )
    cancha = models.ForeignKey(
        Cancha,
        on_delete=models.CASCADE
    )
    horario = models.CharField(
        max_length=5,
        choices=HORARIOS
    )
    fecha = models.DateField()
    def __str__(self):
        return f"{self.cliente} - {self.cancha} - {self.fecha}"