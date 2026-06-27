from django.urls import path
from .views import *

urlpatterns = [
    path('', Reserva_home,name='reserva'),
    path('cliente/', ListarCliente, name='listar_clientes'),
    path('cliente/create/', CrearCliente, name='crear_cliente'),
    path('cliente/edit/<int:id>/', EditarCliente, name='editar_cliente'),
    path('cliente/delete/<int:id>/', EliminarCliente, name='eliminar_cliente'),
    path('reserva/', ListarReservas, name='listar_reservas'),
    path('reserva/create/', CrearReserva, name='crear_reserva'),
    path('reserva/edit/<int:id>/', EditarReserva, name='editar_reserva'),
    path('reserva/delete/<int:id>/', EliminarReserva, name='eliminar_reserva'),
    path('reserva/search/', BuscarReserva, name='buscar_reservas'),
]

